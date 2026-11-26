from fastapi import APIRouter, Depends

from core.auth import actor, allow
from core.audit import record
from core.db import transaction
from core.records import scan
from domain import blind_tests_service as service
from domain.blind_tests_model import blind_tests
from domain.blind_tests_schemas import OpenBlindTest, EvaluateBlindTest, RecordVerdict

router = APIRouter()

@router.get('/blind_tests')
def list_blind_tests(user=Depends(actor)):
    with transaction() as conn:
        return scan(conn, blind_tests)


@router.post('/blind_tests/open')
def open_blind_test(data: OpenBlindTest, user=Depends(actor)):
    allow(user, ('reviewer',))
    with transaction() as conn:
        output = service.open_blind_test(conn, user, data)
        record(conn, user, 'blind_tests.open')
        return output


@router.post('/blind_tests/evaluate')
def evaluate_blind_test(data: EvaluateBlindTest, user=Depends(actor)):
    allow(user, ('reviewer',))
    with transaction() as conn:
        output = service.evaluate(conn, user, data)
        record(conn, user, 'blind_tests.evaluate')
        return output


@router.post('/blind_tests/record-verdict')
def record_verdict(data: RecordVerdict, user=Depends(actor)):
    allow(user, ('reviewer',))
    with transaction() as conn:
        output = service.record_verdict(conn, user, data)
        record(conn, user, 'blind_tests.record_verdict')
        return output
