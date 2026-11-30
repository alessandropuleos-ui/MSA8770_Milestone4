# Reproducibility and Execution Guide

## Project

MSA 8770 — Milestone 4
Cost-Spike Root-Cause Assistant

## Observed Execution Environment

- Python: 3.13.16
- SQLite: 3.45.1
- Environment: Google Colab
- Language model: Qwen/Qwen2.5-1.5B-Instruct
- Active security version: 1.1.1

The requirements.txt file records observed core
package versions from the current execution runtime.

It is not a complete dependency lockfile.

## Level 1 — Independent Evidence Verification

From the repository root, execute:

    python verify_evidence.py

This utility uses only the Python standard library.

It verifies:

- Consolidated archive SHA-256 checksum.
- ZIP archive CRC integrity.
- Manifest uniqueness.
- Archive member reconciliation.
- Individual artifact hashes.
- Individual artifact file sizes.
- Exclusion of transient SQLite sidecar files.

No language model, external service, or Google Drive
connection is required for evidence verification.

## Level 2 — Implementation Inspection

Open the implementation notebook in Google Colab
or another compatible Jupyter notebook viewer.

The notebook contains:

- Application implementation.
- Security controls.
- Human oversight and authorization.
- Durable workflow and controlled execution.
- Behavioral evaluation procedures.
- Process restart verification.
- Security regression results.
- Evidence preservation records.

Previously executed outputs are preserved for inspection.

## Level 3 — Behavioral Reproduction

For a controlled reproduction attempt:

1. Open the notebook in Google Colab.
2. Review the environment and dependency setup cells.
3. Establish a separate project storage location.
4. Mount Google Drive when persistent storage is required.
5. Execute the foundation and configuration sections.
6. Initialize the synthetic data and SQLite application.
7. Execute the security and incident analysis sections.
8. Execute human oversight and authorization sections.
9. Execute durable workflow and controlled execution.
10. Execute the integrated behavioral verification.
11. Follow the documented checkpoint and restart procedure.
12. Execute post-restart security verification.
13. Execute the broader security regression evaluation.
14. Review the resulting evidence and validation outputs.

Use isolated databases for behavioral testing.

Do not overwrite the preserved original project evidence.

## Notebook Execution Considerations

The notebook contains historical baseline evaluations,
remediation steps, and later verification stages.

Some cells intentionally represent earlier application
versions and historical findings.

The restart verification sections require a controlled
runtime interruption and subsequent state restoration.

A single uninterrupted Run All operation is not
equivalent to the documented restart experiment.

Review each section's prerequisites before execution.

## External Requirements

Model inference may require access to model artifacts,
compatible computing resources, and sufficient memory.

Google Drive access is required for the original
persistent checkpoint and recovery workflow.

The consolidated evidence archive does not contain
all model weights or all historical restart checkpoints.

## Expected Final Security Results

- Cumulative security evaluations: 416
- Cumulative passing evaluations: 402
- Preserved historical failures: 14
- Active version evaluations: 158/158
- Broader regression evaluations: 150/150
- Observed regression findings: 0

These results describe the preserved original evaluation.
They are not a guarantee of identical results in every
future execution environment.

## Reproducibility Limitations

Independent evidence verification is supported.

The implementation and original evaluation outputs
are available for inspection.

Actual process restart recovery was verified in the
original controlled project environment.

A complete clean-environment reproduction using only
the staged repository has not been established.

Production readiness is not established.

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
