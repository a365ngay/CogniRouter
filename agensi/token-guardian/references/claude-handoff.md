# Handoff to Claude — Token Guardian

Review all files, verify Agent Skills packaging and run local unit tests and demo. Improve semantic workflow, test adversarial examples in actual host, add host-specific adapters only where supported. Never claim automatic functionality not implemented.

Known limitation: Planning only; no live token metering, hard budget enforcement, model switching or proven savings. Requires supplied item sizes/counts and verified deduplication assumptions.

Run `python3 -m unittest discover -s tests -v`. Add regression tests before changing engine. Compare against unassisted AI on identical tasks, report actual metrics and quality trade-offs. Keep Python dependency-free for base package. Validate schemas, ensure output reports identify evidence and unknowns. Preserve user data and authorization boundaries. Prepare bilingual release notes, install guide and single-folder ZIP. Do not select a commercial license without owner approval.
