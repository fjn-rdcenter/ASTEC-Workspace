# Bộ dữ liệu vàng

Mỗi case một thư mục:

```
evaluation/golden/<ten-case>/
  spec/                       # tài liệu spec gốc
  approved_testcases.json     # test case QA lead đã duyệt
```

`approved_testcases.json`:

```json
[
  {"id": "G-001", "title": "Đăng nhập thành công với Admin", "expected_result": "Chuyển tới Dashboard Admin"}
]
```

Chạy: `testgen eval` → kết quả trong `runs/eval_report.json` (recall, các case bị sót, số finding major còn lại).
Chạy lại sau mỗi lần sửa prompt, `plugins/testgen/references/test_design_rules.md` hoặc `ASTEC-Context/shared/` để biết thay đổi tốt lên hay xấu đi.
