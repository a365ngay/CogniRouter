# Actual local checks

Windows 11, Python 3.12.1; `python -m unittest discover -s tests -v` from the skill folder.

```text
test_bom_and_crlf_input (test_cli.CliPortabilityTests.test_bom_and_crlf_input) ... ok
test_malformed_input_exits_2 (test_cli.CliPortabilityTests.test_malformed_input_exits_2) ... ok
test_vietnamese_output_is_utf8 (test_cli.CliPortabilityTests.test_vietnamese_output_is_utf8) ... ok
test_assumption (test_engine.EngineTests.test_assumption) ... ok
test_confirmed (test_engine.EngineTests.test_confirmed) ... ok
test_cycle (test_engine.EngineTests.test_cycle) ... ok
test_dependency (test_engine.EngineTests.test_dependency) ... ok
test_duplicate (test_engine.EngineTests.test_duplicate) ... ok
test_inferred (test_engine.EngineTests.test_inferred) ... ok
test_missing (test_engine.EngineTests.test_missing) ... ok
test_no_authority (test_engine.EngineTests.test_no_authority) ... ok
test_question (test_engine.EngineTests.test_question) ... ok
test_ready (test_engine.EngineTests.test_ready) ... ok

----------------------------------------------------------------------
Ran 13 tests in <time>

OK
```

Demo CLI `python scripts/engine.py examples/demo-input.json` executed successfully (exit 0).

`tests/test_cli.py` covers what differs between operating systems: UTF-8 input with BOM and CRLF line endings (as written by PowerShell or Notepad), Vietnamese text printed through a non-UTF-8 console code page, and exit code 2 on malformed input. The engines use only the Python standard library and `pathlib`; macOS and Linux runs were not executed for this release. Model behavior evaluations and host installation have not been run.
