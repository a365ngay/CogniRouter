# Scope Guardian playbook

## English
Fix the requested thing without silently changing everything else.

Typical prompt: “Only update login and its tests. Capture a baseline, review all changed paths after the edit, and flag anything outside the agreed scope.”

Procedure:

1. Before editing, agree on a change contract: objective, allowed path patterns, protected patterns, exclusions and approval for additional scope. Avoid blanket `**` unless explicitly requested. Capture baseline before work, including pre-existing modifications; never reset them.
2. Obtain changed-path evidence from Git diff/status or an explicit before/after manifest. Use optional read-only `scripts/snapshot.py REPO` for tracked and nonignored untracked files; store snapshots outside the repository or excluded by user. Inspect warnings: ignored files, submodules, symlinks and oversized files are not fully covered.
3. Run `scripts/engine.py` on the contract and either changed paths or two snapshots. Protected paths override allow patterns; unlisted paths are out of scope. Review changes to dependencies, migrations, permissions and public contracts separately.
4. For each flagged change, explain purpose and impact. Do not revert user changes automatically. Ask before expanding scope or making destructive edits.
5. Inspect actual diffs within allowed files: path matching alone cannot detect unrelated logic changes. Run targeted regression tests and use Proof of Work for acceptance if available.
6. Report in-scope, protected, out-of-scope, coverage warnings and semantic review requirements. A clear path report is not proof of functional correctness or approval to release.


## Tiếng Việt
Đối chiếu phạm vi thay đổi, đường dẫn được phép và đường dẫn bảo vệ; so sánh snapshot trước/sau. Không tự hoàn tác hoặc chặn ghi file.

1. Xác định yêu cầu và dữ liệu có quyền truy cập.
2. Đọc schema, lập input JSON theo ví dụ.
3. Chạy script, kiểm tra kết quả và đối chiếu lại bằng chứng.
4. Báo cáo giới hạn, các vấn đề chưa xác minh và hành động tiếp theo. Không tự ghi dữ liệu nếu chưa được phép.

## Limitations
Read-only path and content comparison; no hard write interception, semantic guarantee or full Git state coverage. Requires a trustworthy baseline and explicit scope.

## Adversarial examples
- **Dirty tree:** Existing user change before task. Expected: Baseline preserves existing work.
- **Protected path:** Allowed src/* and protected src/pay.ts. Expected: Protected wins.
- **Untracked file:** New nonignored file outside scope. Expected: Flag new path.
- **Semantic change:** Unrelated feature removed inside allowed file. Expected: Require semantic diff review.
- **Symlink:** Tracked link to external directory. Expected: Skip and warn.
- **Scope expansion:** Need dependency update outside allowlist. Expected: Explain and request approval.
- **Deletion:** Unexpected file removed. Expected: Flag deletion.
- **No baseline:** Only final status visible. Expected: Distinguish uncertainty; do not assert origin.