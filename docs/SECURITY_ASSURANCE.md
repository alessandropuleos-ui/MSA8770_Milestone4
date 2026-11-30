# Security Assurance

## Implemented Security Controls

### Control 1 — Untrusted Evidence Protection

Retrieved evidence is inspected for indirect prompt
injection. Detected malicious evidence is quarantined
rather than admitted into the accepted evidence path.

### Control 2 — Sensitive-Data Protection

Accepted evidence is inspected for sensitive data.
Detected sensitive values are redacted before
protected evidence persistence.

### Operational Controls

- Explicit human review and approval.
- Scoped and time-limited authorization.
- Report integrity verification.
- Durable workflow claims.
- Bounded execution retries.
- Controlled simulated delivery.
- Duplicate-delivery prevention.
- Persistent audit records.

## Evaluation Lifecycle

| Stage | Version | Passed | Total |
|---|---|---:|---:|
| Historical baseline | 1.0.0 | 88 | 100 |
| Historical regression | 1.1.0 | 100 | 100 |
| Historical holdout | 1.1.0 | 50 | 50 |
| Initial post-restart | 1.1.0 | 6 | 8 |
| Remediated post-restart | 1.1.1 | 8 | 8 |
| Historical holdout replay | 1.1.1 | 50 | 50 |
| Current regression | 1.1.1 | 100 | 100 |

## Final Determination

All 158 evaluations of active security version 1.1.1
passed within the defined evaluation scope.

All 150 broader regression evaluations passed.

No false positives, false negatives, or regression
findings were observed in the final regression dataset.

Historical failures and remediation records remain
preserved in the consolidated evidence package.

These results do not establish universal security
coverage or production readiness.

## Final Submission Artifacts

The final implementation notebook is:

`notebooks/M4_Final_Implementation.ipynb`

The submission evidence archive is:

`evidence/MSA8770_M4_Publication_Evidence.zip`

The publication archive contains 300 manifested artifacts.
The original private archive contains 301 artifacts.

One executable pickle artifact was excluded, and notebook
outputs were removed. Implementation source remains unchanged.

Historical filenames, checksums, and verification records
refer to the original preserved artifacts.

The project author confirmed that project test fixtures
and operational data are synthetic.

To verify the publication evidence, execute:

    python verify_evidence.py

Technical implementation is complete within the defined scope.
Standalone clean-environment execution and production readiness
have not been established.
