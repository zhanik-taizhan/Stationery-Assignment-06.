# Assignment 06 — Stationery Stock Checker

Taizhan Zhantemir, 24B032044. Fictional inventory only.

- `Initial/`: preserved first code-based version; known defects, not for release.
- `Final/`: corrected code-based version. Open `Final/index.html` directly (no build or external library).
- `LowCode/flows.json`: actual Node-RED export with HTTP, template, validation, switch, change and response nodes. `LowCode/settings.js`: localhost-only configuration on port 1886.
- `Evidence/`: before/after diff, real tests, browser screenshots, review records and timing.
- `verify.cjs`: identical contract tests for both versions; `node verify.cjs --live` checks the deployed Node-RED HTTP endpoint, not a preview or simulator.

Windows (Node.js and Node-RED were used in Practice 12): extract the package completely, then double-click `RUN_Assignment06.cmd`. Enter your official group and optional human review/effort notes. It starts Node-RED in a separate window, runs the test suite and generates an updated report. Keep the server window open. The editor is http://127.0.0.1:1886 and the actual low-code demo is http://127.0.0.1:1886/stock. Open `Final/index.html` for the code-based demo. Compare both on Notebook, quantity 5, and test 1.5 and 101. Confirm the results yourself. The starter copies the export into a separate local runtime directory; the source is not overwritten. Do not expose the editor publicly.

If automatic startup fails, run `start-node-red.cmd` in a separate terminal, then `node verify.cjs --live` in the project root. On Windows use `node capture.cjs` to capture the real browser demonstration and create PDF if Chrome/Edge is available. Otherwise open Assignment06_Report.html and print to PDF. Save any manual screenshots to Evidence and include them with the submission. Check the actual group, report, links and test results before submitting. Do not submit the pending-report version as a completed runtime test.

If the instructor requires a source link, upload `Initial`, `Final`, `LowCode`, `Evidence`, `README.md`, `verify.cjs`, `render-report.cjs`, `capture.cjs`, `report-template.html` and the two CMD starters to a new public repository. Do not upload `.runtime`, `.env`, credentials, browser profiles or installed modules. GitHub Pages can publish the code-based demo from `Final/index.html` (URL suffix `/Final/` when root is published); Node-RED needs a local server. A live site alone is not source evidence.
