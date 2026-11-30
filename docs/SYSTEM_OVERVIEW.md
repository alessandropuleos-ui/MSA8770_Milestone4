# System Overview

## Purpose

Detect unexpected cloud expenditure and support
evidence-based, human-reviewed incident reporting.

## Application Workflow

1. Generate synthetic cloud billing and resource data.
2. Detect abnormal expenditure.
3. Initialize a persistent incident.
4. Retrieve supporting evidence.
5. Inspect untrusted evidence for prompt injection.
6. Detect and redact sensitive data.
7. Generate structured AI-assisted incident analysis.
8. Submit the report for human review.
9. Create scoped authorization after valid approval.
10. Create and claim a durable workflow event.
11. Verify authorization and execution boundaries.
12. Perform controlled simulated report delivery.
13. Persist workflow and audit records.

## Architecture

The prototype uses Python application functions,
SQLite persistence, rule-based security controls,
AI-assisted report generation, and simulated
human-review and external-delivery components.

## Recovery

Persistent workflow state supports interruption
recovery, bounded retries, and reconciliation.

Terminal failures require explicit human-authorized
recovery under the documented recovery policy.

Actual process restart verification was completed
in Section 14.

## Execution Boundary

Untrusted evidence cannot grant execution authority.

Execution requires a valid authorization bound to
the approved report, action, and recipient.

External delivery is simulated.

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
