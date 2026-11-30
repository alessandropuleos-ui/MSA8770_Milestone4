# Cost-Spike Root-Cause Assistant

## MSA 8770 — Enterprise AI
### Milestone 4: Governance, Security & Risk Assessment

**Team 2**

- Alessandro Puleo
- Iliyan Charaniya
- Jaron Woods
- Meher Fatima
- Michelle Adamson
- Zahra Kallakuri

**Submission Date:** November 30, 2026

## Project Overview

The Cost-Spike Root-Cause Assistant is an enterprise AI
prototype designed to detect unexpected cloud expenditure,
identify affected resources, retrieve supporting evidence,
generate root-cause explanations, and facilitate
human-reviewed incident reporting.

Milestone 4 consolidates the previous milestone
implementations while strengthening security, governance,
operational reliability, and risk management.

## Implemented Capabilities

- Synthetic cloud-cost data generation.
- Cost-spike detection and incident initialization.
- Secure evidence retrieval and ingestion.
- Prompt-injection detection and quarantine.
- Sensitive-data detection and redaction.
- AI-powered root-cause analysis.
- Human oversight and explicit approval.
- Scoped and time-limited authorization.
- Durable event-driven workflow.
- Bounded retries and human-authorized recovery.
- Controlled and idempotent execution.
- Persistent audit records.
- Process restart and recovery.
- Security regression verification.

## Final Evaluation Results

| Metric | Result |
|---|---:|
| Active security version | 1.1.1 |
| Cumulative security evaluations | 416 |
| Cumulative passing evaluations | 402 |
| Preserved historical failures | 14 |
| Active version evaluations | 158/158 |
| Broader regression evaluations | 150/150 |
| Observed regression findings | 0 |
| Documented capabilities | 16 |
| Verified capabilities within defined scope | 15 |
| Manifested evidence artifacts | 301 |
| Operational audit records preserved | 53 |

Historical failures are intentionally retained to
demonstrate the evaluation and remediation lifecycle.

## Repository Organization

| Directory | Contents |
|---|---|
| notebooks/ | Implementation and executed evaluation notebook |
| docs/ | System, security, and limitations documentation |
| evidence/ | Verified consolidated evidence package |
| verification/ | Artifact and packaging verification records |

## Execution Environment

The implementation was developed using Python,
Google Colab, SQLite, synthetic cloud-cost data,
and a local language-model inference workflow.

See docs/REPRODUCIBILITY.md and docs/RECOVERY_GUIDE.md for execution and recovery instructions.

Run `python verify_evidence.py` from the repository root to verify the consolidated evidence archive.

## Security and Governance

The prototype separates untrusted evidence from
execution authority, requires explicit human approval,
enforces scoped authorization, and maintains durable
workflow and audit state.

External report delivery remains simulated.

## Assurance Scope

The evaluation establishes assurance within the tested
synthetic and simulated operational environment.

Production readiness is not established.

## Team Contributions

Individual contributions must be supported by
verifiable implementation, documentation, testing,
or repository evidence.

Individual team responsibilities, contribution evidence, attribution status, and AI-use disclosure are documented in docs/TEAM_CONTRIBUTIONS.md.

## Repository Status

Local repository staging prepared.

Remote repository publication and public-release
review remain pending.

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
