# Evidence rules

## Evidence classes
| kind | Suitable use | Limitations |
|---|---|---|
| local-file | Inspect an approved local file at a known revision; exact text excerpt when available | File presence, hash, excerpt do not prove functional correctness |
| observed-tool | Record direct observation from an authorized tool, including a test actually run, remote document or UI inspection | Tool receipt, revision and locator required; local checker cannot authenticate it |
| supplied-report | Analyze a provided log or test report as a document | Proves what report says, not that tests were independently executed; cannot alone establish runtime behavior |
| claim | Completion message, assertion or inference | Never sufficient for PASS/PARTIAL/FAIL |

Record `observation` as a factual description and `limitations` as the boundary. For observed-tool use a stable tool/result locator and identify the origin (e.g., actual browser tool, actual test execution, supplied CI run link). Do not use an invented receipt. If evidence is stale or wrong revision, mark the criterion UNKNOWN unless another sufficient current observation resolves it. If cross-revision comparison is intentional, preserve separate revisions and document why.

Each local-file path is relative to a user-approved root, not the skill directory by default. Paths must not traverse or use symlinks. Include SHA-256 of the original bytes. Optional `excerpt` contains start_line/end_line (1-based inclusive) and exact text from UTF-8 `splitlines()` joined by LF. Avoid including sensitive text. For PDFs, spreadsheets and images use appropriate tools and specify semantic locator; omit line excerpt where inappropriate. Never claim the checker parsed those files semantically.

## Evidence sufficiency rubric (human/agent judgment)
1. Relevance: does it establish the exact criterion rather than a nearby feature?
2. Coverage: are all required cases demonstrated, including critical negative cases?
3. Provenance: which artifact or tool was actually accessed, by whom, and at what revision?
4. Directness: observed result vs inference vs someone else's claim.
5. Consistency: does contradictory evidence exist? If unresolved, do not mark PASS.
6. Scope: can an absence be proven within the agreed search scope? If not, UNKNOWN.

For PASS include a direct observation, not just a pointer. For FAIL describe the observed mismatch. For PARTIAL specify verified and missing portions. UNKNOWN and N/A may have no evidence IDs if the rationale documents the missing access or applicability; N/A needs a baseline reference. Evidence is a ledger, not a cryptographic attestation or proof of authorship.
