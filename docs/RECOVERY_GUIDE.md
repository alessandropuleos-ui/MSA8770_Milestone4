# Persistent Storage and Recovery Guide

## Original Storage Organization

The original project uses persistent Google Drive
storage for notebook versions, checkpoints, evidence
backups, deliverables, and repository staging.

The operational application database uses SQLite.

## Before a Controlled Restart

1. Preserve the current notebook version.
2. Create a consistent SQLite database backup.
3. Preserve required application function definitions.
4. Preserve required configuration and dependencies.
5. Generate the checkpoint artifact manifest.
6. Verify checkpoint hashes and archive integrity.
7. Preserve the checkpoint and recovery handoff metadata.

## After a Controlled Restart

1. Mount the persistent project storage.
2. Locate the intended checkpoint and handoff metadata.
3. Verify the checkpoint SHA-256 fingerprint.
4. Restore the checkpoint into an isolated runtime.
5. Reconstruct the required application functions.
6. Restore configuration and runtime dependencies.
7. Verify SQLite integrity and foreign-key consistency.
8. Reconcile the active security configuration.
9. Resume the documented recovery scenarios.
10. Verify that protected operational state is preserved.

## Previously Verified Recovery Scenarios

- Pending human approval surviving a process restart.
- Durable workflow interruption and recovery.
- Stale worker rejection.
- Controlled resumed execution.
- Duplicate-delivery prevention.
- Completed execution reconciliation.

These scenarios were evaluated in Section 14.

## Recovery Safety

Do not restore an unverified checkpoint.

Do not overwrite the preserved operational database.

Do not load serialized Python objects from untrusted
sources.

Do not assume that an evidence archive is equivalent
to a complete runtime checkpoint.

## Repository Recovery Scope

The repository preserves the implementation notebook
and consolidated recovery evidence.

The original runtime checkpoint remains a separate
persistent project artifact.

Access to the original checkpoint or regeneration of
equivalent runtime state is required to reproduce the
original checkpoint-based recovery procedure.

External report delivery and reviewer identities
remain simulated.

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
