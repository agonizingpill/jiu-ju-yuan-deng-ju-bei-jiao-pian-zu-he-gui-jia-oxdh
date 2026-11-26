from datetime import datetime, timezone

from fastapi import HTTPException

from core.queueing import submit, result, view
from core.records import get, insert, need, scan, update
from domain.gel_reels_model import gel_reels
from domain.gel_curves_model import gel_curves
from domain.blind_tests_model import blind_tests

MIN_TRAINING = 12


def open_blind_test(conn, user, data):
    need(len(set(data.reels)) == len(data.reels), '留验卷不可重复')
    for reel in data.reels:
        get(conn, gel_reels, reel)
    signed = [curve for curve in scan(conn, gel_curves) if curve['rechecked']]
    training = [{'code': curve['code'], 'bands': curve['bands']}
                for curve in signed if curve['reel'] not in data.reels]
    need(len(training) >= MIN_TRAINING, f'开单时已复测训练读数不足 {MIN_TRAINING} 笔')
    return insert(conn, blind_tests, code=data.code, reels=data.reels, error_limit=data.error_limit,
                  training=training, baseline=[curve['code'] for curve in signed], samples=None,
                  token=None, verdict=None, status='收样中', created_at=datetime.now(timezone.utc))


def collect_samples(conn, order):
    baseline = set(order['baseline'])
    curves = scan(conn, gel_curves)
    samples = {}
    for reel in order['reels']:
        candidates = [curve for curve in curves
                      if curve['reel'] == reel and curve['rechecked'] and curve['code'] not in baseline]
        if candidates:
            first = min(candidates, key=lambda curve: (curve['signed_at'] is None, curve['signed_at'], curve['code']))
            samples[reel] = {'code': first['code'], 'bands': first['bands']}
    return samples


def evaluate(conn, user, data):
    order = get(conn, blind_tests, data.code, lock=True)
    need(order['status'] != '已判定', '盲测已有结论，不可重复判定')
    token = order['token']
    if token:
        try:
            state = view(user, token)
            if state['status'] != 'rejected':
                return {'token': token, 'status': 'queued'}
        except HTTPException:
            pass  # 计算凭据已过期，按锁定样本重新提交
    samples = order['samples']
    if samples is None:
        samples = collect_samples(conn, order)
        missing = [reel for reel in order['reels'] if reel not in samples]
        need(not missing, '留验卷 ' + '、'.join(missing) + ' 尚无开单后签认的验收样')
    run = submit(user, {'kind': 'holdout', 'order': order['code'], 'training': order['training'],
                        'samples': samples, 'error_limit': order['error_limit']})
    update(conn, blind_tests, data.code, samples=samples, token=run['token'], status='判定中')
    return run


def record_verdict(conn, user, data):
    order = get(conn, blind_tests, data.code, lock=True)
    need(order['token'], '请先提交判定计算')
    need(order['token'] == data.token, '计算凭据与本单不符')
    if order['status'] == '已判定':
        return order
    run = result(user, data.token)
    return update(conn, blind_tests, data.code, verdict=run['result'], status='已判定')
