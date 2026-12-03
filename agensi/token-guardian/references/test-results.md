# Actual local checks

Windows 11, Python 3.12.1; `python -m unittest discover -s tests -v` from the skill folder.

```text
test_bom_and_crlf_input (test_cli.CliPortabilityTests.test_bom_and_crlf_input) ... ok
test_malformed_input_exits_2 (test_cli.CliPortabilityTests.test_malformed_input_exits_2) ... ok
test_vietnamese_output_is_utf8 (test_cli.CliPortabilityTests.test_vietnamese_output_is_utf8) ... ok
test_bad_hash (test_engine.EngineTests.test_bad_hash) ... ok
test_boundary (test_engine.EngineTests.test_boundary) ... ok
test_dedup (test_engine.EngineTests.test_dedup) ... ok
test_defer (test_engine.EngineTests.test_defer) ... ok
test_duplicate_id (test_engine.EngineTests.test_duplicate_id) ... ok
test_invalid_cost (test_engine.EngineTests.test_invalid_cost) ... ok
test_no_claim (test_engine.EngineTests.test_no_claim) ... ok
test_no_dedup (test_engine.EngineTests.test_no_dedup) ... ok
test_priority (test_engine.EngineTests.test_priority) ... ok
test_required (test_engine.EngineTests.test_required) ... ok

----------------------------------------------------------------------
Ran 13 tests in <time>

OK
```

Demo CLI `python scripts/engine.py examples/demo-input.json` executed successfully (exit 0).

`tests/test_cli.py` covers what differs between operating systems: UTF-8 input with BOM and CRLF line endings (as written by PowerShell or Notepad), Vietnamese text printed through a non-UTF-8 console code page, and exit code 2 on malformed input. The engines use only the Python standard library and `pathlib`; macOS and Linux runs were not executed for this release. Model behavior evaluations and host installation have not been run.
