# MVP verification record

Local Python unit tests executed during packaging; 20 passed. These test the checker, not LLM judgment. Agent-level evaluation seeds (27) have not been executed. Claude upload and cross-host compatibility are not verified. No license selected.

```text
test_boolean_not_line_number (test_checker.CheckerTests.test_boolean_not_line_number) ... ok
test_claim_only (test_checker.CheckerTests.test_claim_only) ... ok
test_critical_optional_invalid (test_checker.CheckerTests.test_critical_optional_invalid) ... ok
test_demo (test_checker.CheckerTests.test_demo) ... ok
test_duplicate_ids (test_checker.CheckerTests.test_duplicate_ids) ... ok
test_duplicate_json_key (test_checker.CheckerTests.test_duplicate_json_key) ... ok
test_excerpt_mismatch (test_checker.CheckerTests.test_excerpt_mismatch) ... ok
test_hash_mismatch (test_checker.CheckerTests.test_hash_mismatch) ... ok
test_missing_file (test_checker.CheckerTests.test_missing_file) ... ok
test_na_not_denominator (test_checker.CheckerTests.test_na_not_denominator) ... ok
test_no_evidence (test_checker.CheckerTests.test_no_evidence) ... ok
test_no_root (test_checker.CheckerTests.test_no_root) ... ok
test_nonlocal_unverified (test_checker.CheckerTests.test_nonlocal_unverified) ... ok
test_optional_does_not_gate (test_checker.CheckerTests.test_optional_does_not_gate) ... ok
test_partial_blocks (test_checker.CheckerTests.test_partial_blocks) ... ok
test_path_traversal (test_checker.CheckerTests.test_path_traversal) ... ok
test_symlink (test_checker.CheckerTests.test_symlink) ... ok
test_unknown_reference (test_checker.CheckerTests.test_unknown_reference) ... ok
test_wrong_decision (test_checker.CheckerTests.test_wrong_decision) ... ok
test_zero_denominator (test_checker.CheckerTests.test_zero_denominator) ... ok

----------------------------------------------------------------------
Ran 20 tests in 0.005s

OK

```
