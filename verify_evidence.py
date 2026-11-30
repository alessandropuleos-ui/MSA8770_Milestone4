"""Verify the integrity of the publication evidence archive."""

import csv
import io
import hashlib
import zipfile
import stat

from pathlib import Path, PurePosixPath


def require(condition, message):
    if not condition:
        raise ValueError(message)


def main():

    root = Path(__file__).resolve().parent

    archive_path = (
        root / "evidence"
        / "MSA8770_M4_Publication_Evidence.zip"
    )

    checksum_path = archive_path.with_suffix(".zip.sha256")

    expected_hash = checksum_path.read_text(
        encoding="utf-8"
    ).split()[0]

    actual_hash = hashlib.sha256(
        archive_path.read_bytes()
    ).hexdigest()

    require(
        actual_hash == expected_hash,
        "Archive checksum mismatch"
    )

    manifest_name = "evidence_package_manifest.csv"

    with zipfile.ZipFile(archive_path) as archive:

        require(
            archive.testzip() is None,
            "Archive CRC verification failed"
        )

        names = archive.namelist()

        require(
            len(names) == len(set(names)),
            "Duplicate archive members"
        )

        for member in archive.infolist():

            path = PurePosixPath(member.filename)

            require(
                not path.is_absolute()
                and ".." not in path.parts
                and "\\" not in member.filename,
                "Unsafe archive path"
            )

            require(
                not stat.S_ISLNK(member.external_attr >> 16),
                "Symbolic link detected"
            )

            require(
                path.suffix.lower() not in {".pkl", ".pickle"},
                "Excluded serialization artifact detected"
            )

            require(
                not member.filename.endswith(
                    (".db-wal", ".db-shm")
                ),
                "Transient database sidecar detected"
            )

        records = list(csv.DictReader(
            io.StringIO(
                archive.read(manifest_name).decode("utf-8")
            )
        ))

        manifested_paths = [
            row["archive_path"] for row in records
        ]

        require(
            len(manifested_paths) == len(set(manifested_paths)),
            "Duplicate manifest entries"
        )

        require(
            set(names) == set(manifested_paths) | {manifest_name},
            "Manifest reconciliation failed"
        )

        verified = 0

        for row in records:

            content = archive.read(row["archive_path"])

            require(
                len(content) == int(row["file_size_bytes"]),
                "Artifact size mismatch"
            )

            require(
                hashlib.sha256(content).hexdigest() == row["sha256"],
                "Artifact checksum mismatch"
            )

            verified += 1

    print("Archive checksum: PASS")
    print("Archive CRC: PASS")
    print("Archive member safety: PASS")
    print("Manifest reconciliation: PASS")
    print(f"Artifact verification: {verified}/{len(records)}")
    print("PUBLICATION EVIDENCE VERIFICATION: PASS")


if __name__ == "__main__":
    main()
