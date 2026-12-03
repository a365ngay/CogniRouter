# Actual local checks

Windows 11, Python 3.12.1; `python -m unittest discover -s tests -v` from the skill folder.

```text
test_bom_and_crlf_input (test_cli.CliPortabilityTests.test_bom_and_crlf_input) ... ok
test_malformed_input_exits_2 (test_cli.CliPortabilityTests.test_malformed_input_exits_2) ... ok
test_vietnamese_output_is_utf8 (test_cli.CliPortabilityTests.test_vietnamese_output_is_utf8) ... ok
test_absolute (test_engine.EngineTests.test_absolute) ... ok
test_allow (test_engine.EngineTests.test_allow) ... ok
test_default_deny (test_engine.EngineTests.test_default_deny) ... ok
test_delete (test_engine.EngineTests.test_delete) ... ok
test_no_claim (test_engine.EngineTests.test_no_claim) ... ok
test_protected (test_engine.EngineTests.test_protected) ... ok
test_snapshot (test_engine.EngineTests.test_snapshot) ... ok
test_traversal (test_engine.EngineTests.test_traversal) ... ok
test_warning (test_engine.EngineTests.test_warning) ... ok
test_windows (test_engine.EngineTests.test_windows) ... ok
test_ignored_and_symlink (test_snapshot.SnapshotTests.test_ignored_and_symlink) ... ok
test_real_repo (test_snapshot.SnapshotTests.test_real_repo) ... ok

----------------------------------------------------------------------
Ran 15 tests in <time>

OK
```

Demo CLI `python scripts/engine.py examples/demo-input.json` executed successfully (exit 0).

`tests/test_cli.py` covers what differs between operating systems: UTF-8 input with BOM and CRLF line endings (as written by PowerShell or Notepad), Vietnamese text printed through a non-UTF-8 console code page, and exit code 2 on malformed input. The engines use only the Python standard library and `pathlib`; macOS and Linux runs were not executed for this release. Model behavior evaluations and host installation have not been run.
