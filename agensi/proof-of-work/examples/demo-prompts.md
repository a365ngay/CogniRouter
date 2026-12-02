# Sample prompts (VI / EN)
- Dùng Proof of Work kiểm tra source code này so với BRD. Chỉ đánh PASS khi có bằng chứng đủ; không sửa code. Xuất bảng nghiệm thu và các blocker.
- Kiểm tra báo cáo KPI và file Excel nguồn: đối soát số liệu, phân biệt kế hoạch/thực tế, trích dẫn ô dữ liệu.
- Kiểm tra phiên bản này đã đủ điều kiện go-live theo checklist hay chưa; ghi rõ phần chưa được test.
- Use Proof of Work to independently audit this AI-generated implementation against the original task. Identify stubs and unverified runtime behavior. Do not modify files.
- Verify this report against the provided source data and distinguish missing evidence from demonstrated errors.

Local demo command from skill root:
`python3 scripts/check_audit.py examples/demo-audit.json --root examples` (on Windows: `python` or `py`)
Expected: exit 0 for report/integrity checks, computed NOT_READY, verified fraction 1/3. These are intentionally different concepts.
