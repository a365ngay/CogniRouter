# Domain playbooks

Choose only relevant checks; don't turn suggestions into mandatory requirements.

## Software / coding agents
- Establish branch/commit, requested behavior and acceptance criteria. Inspect diff, entrypoints, call chains, migrations, configurations, and existing tests. Check for mock/stub/TODO, hardcoded success and swallowed errors; distinguish suspicious code from demonstrated defects.
- Verify frontend-backend integration, authorization at server boundaries, persistence and negative cases if required. Use authorized targeted tests in a sandbox; record exact command, exit status, test count, actual assertions, revision and failure details. Never execute arbitrary untrusted repository code by default.
- Build success proves compilation only. Test success proves the scenarios exercised only. No environment or runtime access => UNKNOWN for runtime-only criteria.

## Office deliverables / reports
- Check required files, readability, section coverage, tables, formulas, totals, units, dates, consistency and requested formatting. Compare numbers to source data, cite page/sheet/cell, independently recompute when possible.
- For Word/PDF/Slides, review rendered output if visual fidelity is required; text extraction alone cannot prove layout. For Excel, distinguish formula inspection, cached values, and independent recalculation. For charts, compare underlying values and labels to sources.
- Distinguish actual vs planned values. If source data is missing, mark accuracy criteria UNKNOWN, even if the report looks complete.

## Website / UI
- Verify requested routes, visible content, links, interaction, accessibility and responsive behavior at relevant viewport sizes. Screenshot evidence is visual only, not proof of backend behavior. Record target URL/build, viewport and tool observations. Do not submit transactions or alter live data without permission.

## Data / analytics
- Check source scope, filters, date window, joins, nulls, duplicates, denominators, rounding and reconciliation. Independently recompute sampled or full totals as appropriate. Report sample scope; do not extrapolate certainty to untested records.

## Release readiness
- Check explicit release gates: required functionality, targeted regressions, unresolved severity, migrations/rollback, observability and configuration. No production actions. READY refers only to the audit criteria, not authorization to deploy.
