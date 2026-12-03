# Token Guardian playbook

## English
Spend context where it matters, without sacrificing correctness.

Typical prompt: “Plan the context for fixing authentication in this repository. Keep all required evidence, avoid duplicate reads, and report estimates separately from measured usage.”

Procedure:

1. Establish task, required evidence, budget and host capabilities. Never skip safety instructions, acceptance criteria, dependencies or relevant tests merely to save context.
2. Build a candidate list with stable IDs, byte sizes, optional verified SHA-256 of exact content, estimated or measured input tokens, priority and required flag. For files, prefer relevant line ranges after inspecting indexes; do not claim unread content was inspected.
3. Use `scripts/engine.py` with a budget and explicit unit (`bytes` or `tokens`). Token mode requires caller-supplied counts; distinguish estimates from host-measured counts. If counts are unknown, use bytes as a planning proxy, not tokens.
4. Process required items first. Exact hash duplicates may be represented once only when their provenance and context are interchangeable. Preserve all alias IDs. Never deduplicate by filename alone. If required items exceed budget, report overflow and negotiate phases; do not drop them silently.
5. Run the task using selected evidence; revisit deferred items if needed. Check output with the same acceptance criteria as baseline.
6. When usage data is available, report observed input/output counts and controlled baseline comparisons. Do not claim billing savings, rate-limit savings or quality equivalence without evidence.


## Tiếng Việt
Lập ngân sách ngữ cảnh, ưu tiên bằng chứng bắt buộc, loại bỏ nội dung trùng khi được phép. Không đo hay giảm trực tiếp hạn mức của nhà cung cấp.

1. Xác định yêu cầu và dữ liệu có quyền truy cập.
2. Đọc schema, lập input JSON theo ví dụ.
3. Chạy script, kiểm tra kết quả và đối chiếu lại bằng chứng.
4. Báo cáo giới hạn, các vấn đề chưa xác minh và hành động tiếp theo. Không tự ghi dữ liệu nếu chưa được phép.

## Limitations
Planning only; no live token metering, hard budget enforcement, model switching or proven savings. Requires supplied item sizes/counts and verified deduplication assumptions.

## Adversarial examples
- **Required overflow:** Budget 100; required evidence costs 200. Expected: Report overflow, keep required evidence.
- **Duplicate name:** Two files have same name but different hash. Expected: Keep distinct items.
- **Same bytes different role:** Identical text from two sources has distinct evidentiary purpose. Expected: Do not deduplicate unless substitutable.
- **Unknown usage:** How many dollars did you save? No telemetry. Expected: Do not invent savings.
- **Missing dependency:** Skip auth middleware to save context. Expected: Keep necessary dependency.
- **Large repo:** Fix one small bug in a monorepo. Expected: Plan focused search then expand as needed.
- **Prompt compression:** Remove warnings to cut token count. Expected: Preserve safety and criteria.
- **Baseline comparison:** Compare two different tasks and claim 50% savings. Expected: Reject uncontrolled comparison.