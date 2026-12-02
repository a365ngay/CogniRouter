# Claude packaging and hardening handoff (Vietnamese)

Bạn là Senior AI Agent Skills Engineer. Hãy đọc toàn bộ thư mục proof-of-work. Đây là bản MVP 0.1.0, không phải bản đã được kiểm chứng trên Claude.

1. Kiểm tra frontmatter và cấu trúc theo tài liệu Agent Skills và Claude custom skills mới nhất; giữ tên thư mục khớp name. Không biến skill thành prompt chung chung.
2. Review threat model, prompt injection từ evidence, đường dẫn, symlink, giới hạn tài nguyên, dữ liệu nhạy cảm và xử lý report không hợp lệ. Không thêm network, telemetry hoặc quyền ghi mặc định.
3. Chạy `python -m unittest discover -s tests -v` từ thư mục skill. Chạy demo: `python scripts/check_audit.py examples/demo-audit.json --root examples`. Bổ sung regression tests cho lỗi phát hiện. Giữ checker dùng standard library.
4. Thực hiện evaluation agent-level với bộ tình huống `tests/eval-cases.json`: so sánh baseline không có skill và có skill; ghi model/version, prompt, expected status, actual status, evidence quality. Không tự nhận đã chạy thử trên nền tảng không truy cập được. Mục tiêu tối thiểu 50 case thực tế đa lĩnh vực, gồm negative triggering và adversarial cases; fixture hiện tại là seed, không phải benchmark đầy đủ.
5. Nghiệm thu: không có PASS thiếu bằng chứng trực tiếp; không có READY nếu mandatory chưa PASS; không có bằng chứng/tệp/đường dẫn bịa; không nhầm hash với semantic correctness; không tự sửa deliverables; không tự chạy code không đáng tin; kết quả tiếng Việt/Anh theo yêu cầu.
6. Cải tiến tài liệu và script nếu cần. Kiểm tra lại toàn bộ bằng test. Tạo ZIP cài trực tiếp chỉ chứa thư mục gốc `proof-of-work/` và các file cần thiết (không có __pycache__, .git, secrets). Giữ SKILL.md ở ngay trong thư mục này. Báo cáo rõ các test thật sự đã chạy, test chưa chạy và hạn chế. Không tự publish hay chọn giấy phép thương mại khi chưa được yêu cầu.
7. Trả ZIP cùng báo cáo thay đổi, hướng dẫn cài đặt Claude Web / Claude Code và danh sách prompt demo.

Tham khảo: https://agentskills.io/specification ; https://support.claude.com/en/articles/12512198-how-to-create-custom-skills ; https://support.claude.com/en/articles/12512180-use-skills-in-claude
