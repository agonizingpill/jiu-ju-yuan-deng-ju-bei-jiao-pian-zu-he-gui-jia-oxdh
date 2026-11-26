        import {workspace} from '../workspace.js';
        import {el} from '../dom.js';

        const page = {
  "title": "留验盲测与误差判定",
  "module": "留验盲测",
  "caption": "留验盲测单",
  "detail": "开单锁定已复测训练读数，留验卷整卷不参与拟合；收齐各卷开单后最早签认的一笔，按最差一卷的重构均误判定通过与否。",
  "path": "/blind_tests",
  "columns": [
    {
      "name": "code",
      "label": "编号"
    },
    {
      "name": "reels",
      "label": "留验卷"
    },
    {
      "name": "error_limit",
      "label": "误差上限"
    },
    {
      "name": "status",
      "label": "状态"
    },
    {
      "name": "samples",
      "label": "验收样"
    },
    {
      "name": "verdict",
      "label": "结论"
    },
    {
      "name": "token",
      "label": "计算凭据"
    },
    {
      "name": "created_at",
      "label": "开单时间"
    }
  ],
  "layout": "stack",
  "view": "table",
  "actions": [
    {
      "name": "evaluate_blind_test",
      "label": "收齐后提交判定",
      "path": "/blind_tests/evaluate",
      "fields": [
        {
          "name": "code",
          "label": "盲测单号",
          "kind": "text",
          "initial": "BT-01"
        }
      ],
      "help": "收齐各留验卷验收样后提交，中断重试不换样。",
      "roles": [
        "reviewer"
      ],
      "success": "已提交"
    },
    {
      "name": "record_verdict",
      "label": "登记盲测结论",
      "path": "/blind_tests/record-verdict",
      "fields": [
        {
          "name": "code",
          "label": "盲测单号",
          "kind": "text",
          "initial": "BT-01"
        },
        {
          "name": "token",
          "label": "计算凭据",
          "kind": "token",
          "initial": ""
        }
      ],
      "help": "计算完成后登记结论，重复提交不改写。",
      "roles": [
        "reviewer"
      ],
      "success": "已登记"
    }
  ]
};

        export const {title} = page;
        export const key = "blind_tests";
        export async function render(root, role) {
          await workspace(root, role, page);

        }
