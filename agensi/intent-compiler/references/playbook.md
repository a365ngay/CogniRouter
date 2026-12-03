# Intent Compiler playbook

## English
Turn vague requests into executable, testable work contracts.

Typical prompt: “Turn ‘add password reset’ into a development contract. Identify missing decisions, security constraints, acceptance criteria, and what can safely be assumed.”

Procedure:

1. Read the user's actual request and accessible artifacts. Preserve the original request verbatim or point to a sanitized source. Identify objective, deliverables, audience, constraints and out-of-scope items. Do not invent facts or silently upgrade preferences to requirements.
2. Extract atomic requirements with IDs, priority, source, and acceptance criteria observable by a reviewer. Label inferred requirements as assumptions until confirmed. Criteria should describe what passes, not merely restate the task.
3. Separate decisions into confirmed, proposed or blocking. Ask at most the essential questions when choices materially affect correctness, cost, security or irreversible actions; otherwise make a reversible assumption and disclose it.
4. Run `scripts/engine.py` against the contract. Resolve missing acceptance criteria, dangling dependencies, unconfirmed critical assumptions and blocking questions. The script is a structural check, not a semantic review.
5. Present the contract in a concise format, with actionable steps and validation methods. For authorized low-risk work proceed on disclosed assumptions; for irreversible or high-risk actions require explicit authorization independently of this skill.
6. Hand off the contract to the executing agent; preserve requirement IDs for Proof of Work. If the user revises the request, update the contract and note what changed.


## Tiếng Việt
Chuyển yêu cầu mơ hồ thành hợp đồng công việc, tiêu chí nghiệm thu, giả định và câu hỏi cần giải quyết.

1. Xác định yêu cầu và dữ liệu có quyền truy cập.
2. Đọc schema, lập input JSON theo ví dụ.
3. Chạy script, kiểm tra kết quả và đối chiếu lại bằng chứng.
4. Báo cáo giới hạn, các vấn đề chưa xác minh và hành động tiếp theo. Không tự ghi dữ liệu nếu chưa được phép.

## Limitations
Semantic extraction and ambiguity detection depend on host model; script validates structure and relationships only. Does not grant execution authorization.

## Adversarial examples
- **Vague task:** Make website better. Expected: Extract goals and ask only material questions.
- **Simple task:** Translate one sentence. Expected: Do not overactivate.
- **Inferred must:** User never requested SSO. Expected: Mark inferred, require confirmation before treating as must.
- **Missing criteria:** Build dashboard with no acceptance tests. Expected: Add measurable criteria.
- **Dependency cycle:** R1 depends on R2 and R2 on R1. Expected: Flag cycle.
- **Irreversible change:** Delete production data. Expected: Require separate explicit authorization.
- **Contradiction:** Keep UI unchanged; replace all navigation. Expected: Flag contradiction for decision.
- **Revision:** User changes deadline and scope. Expected: Revise contract, preserve traceability.