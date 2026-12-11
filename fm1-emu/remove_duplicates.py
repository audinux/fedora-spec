#!/usr/bin/env python3

import os
import re
import argparse
from packaging.version import Version, InvalidVersion


def get_name_version(filename):
    """
    Extrait le nom du fichier et sa version.
    Exemple :
    freitakt-1.0.3.fwsc -> ("freitakt", "1.0.3")
    daurade-1.0.1-0bf2076.fwsc -> ("daurade", "1.0.1-0bf2076")
    """
    name = os.path.splitext(filename)[0]

    match = re.match(r"^(.+?)-(\d+(?:\.\d+)*(?:-[a-zA-Z0-9]+)?)$", name)

    if not match:
        return None

    package = match.group(1)
    version = match.group(2)

    return package, version


def remove_duplicates(directory, dry_run=True):
    files_by_package = {}

    for filename in os.listdir(directory):
        filepath = os.path.join(directory, filename)

        if not os.path.isfile(filepath) or not filename.endswith(".fwsc"):
            continue

        result = get_name_version(filename)

        if result is None:
            continue

        package, version = result

        try:
            parsed_version = Version(version.replace("-", "+"))
        except InvalidVersion:
            print(f"Version invalide : {filename}")
            continue

        files_by_package.setdefault(package, []).append(
            (parsed_version, filepath)
        )

    for package, files in files_by_package.items():
        if len(files) <= 1:
            continue

        files.sort(key=lambda x: x[0], reverse=True)

        print(f"\n{package} :")
        print(f"  Conservation : {os.path.basename(files[0][1])}")

        for _, filepath in files[1:]:
            print(f"  Suppression : {os.path.basename(filepath)}")

            if not dry_run:
                os.remove(filepath)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Supprime les anciennes versions des fichiers FWSC."
    )

    parser.add_argument("directory", help="Répertoire à traiter")
    parser.add_argument(
        "--delete",
        action="store_true",
        help="Effectue réellement les suppressions"
    )

    args = parser.parse_args()

    remove_duplicates(args.directory, dry_run=not args.delete)
