# Local UAT simulation — keep the deliberate discrepancy

Follow the [student browser instructions](STUDENT-BROWSER-INSTRUCTIONS.md) for the case sequence, reset checks, and evidence capture.

Open `request-simulator.html` directly from this folder in an already installed modern browser; no server, network or account is required. It is the original complete HTML source with only the download wrapper removed. The original `.html.txt` contains a header and footer: do not rename that whole wrapped download and call it a clean app. Use `uat-report.txt` as a copyable blank report. Create your own Evidence directory beside your working report.

Use Reset case before each submission; enter C01–C03 from the report exactly. Capture the snapshot with build, inputs, status and message (print to PDF or take a screenshot locally); enter your actual file paths and date. Open each saved evidence file before citing it. No PDF is pre-supplied and no account is activated.

Attempt the comparison before reading below. The teaching app is intentionally faulty; do **not** fix it to obtain three passes. The normal nonblank case should pass RQ-01 and the blank case should pass RQ-02. C03 must be compared with RQ-03's rejection requirement, not treated as allowed just because the app accepts it. Keep the conflicting observation, link issue UAT-ISS-01 to C03/RQ-03, and leave it open. Do not rewrite RQ-03 or copy a sample observation as your own. An actual authorized review remains separate.

Optional offline author/checker route with Node.js already installed: from the repo root run `node practice-support/check-uat42.cjs`. It executes the exact extracted submit/reset JavaScript with a minimal DOM test harness, not a browser. A passing **regression check** confirms the deliberate mismatch still exists; it is not a passing C03 or browser/PDF evidence. See [evidence limits](../../../../../practice-support/README.md).
