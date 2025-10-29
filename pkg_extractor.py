#!/usr/bin/env python3
import argparse
import logging
import re
from pathlib import Path


def configure_logger(verbose: bool) -> None:
    """Set up logging configuration."""
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        format="[%(asctime)s] %(levelname)-8s: %(message)s",
        datefmt="%H:%M:%S",
        level=level,
    )


def extract_packages_from_file(file_path: Path) -> set[str]:
    packages = set()
    logging.info(f"Processing file: {file_path}")

    try:
        with file_path.open(encoding="utf-8") as file:
            for line_num, line in enumerate(file):
                raw = line.strip()

                # ignore empty or comment lines
                if not raw or raw.startswith("#"):
                    continue

                # remove inline comments
                raw = raw.split("#", 1)[0].strip()

                # split joined entries
                for package in re.split(r"\|", raw):
                    package = package.strip()
                    if package:
                        packages.add(package)
                        logging.debug(
                            f"  Added package: '{package}'  (line {line_num})"
                        )
    except Exception as e:
        logging.error(f"Error while reading {file_path}: {e}")

    return packages


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Extract, merge, and sort package names from one or more list files."
    )
    parser.add_argument(
        "-i",
        "--input",
        required=True,
        nargs="+",
        type=Path,
        help="One or more input package list files.",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help="Optional output file path. If omitted, results are printed to stdout.",
    )
    parser.add_argument(
        "-v", "--verbose", action="store_true", help="Enable debug logging."
    )

    args = parser.parse_args()
    configure_logger(args.verbose)

    all_packages: set[str] = set()
    logging.info("Starting package extraction")

    for file_path in args.input:
        if not file_path.exists():
            logging.warning(f"File not found, skipping: {file_path}")
            continue
        packages = extract_packages_from_file(file_path)
        all_packages.update(packages)

    if not all_packages:
        logging.warning("No packages extracted from any input files!")
    else:
        logging.info(f"Total unique packages collected: {len(all_packages)}")

    # sort and write
    sorted_pkgs = sorted(all_packages, key=str.lower)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        try:
            with args.output.open(mode="w", encoding="utf-8") as file:
                file.write("\n".join(sorted_pkgs))
                file.write("\n")
            logging.info(f"Written sorted package list → {args.output.resolve()}")
        except Exception as e:
            logging.error(f"Failed to write output file: {e}")
    else:
        print("\n".join(sorted_pkgs))
        logging.info(f"Displayed {len(sorted_pkgs)} packages on stdout")

    logging.info("Process finished successfully")


if __name__ == "__main__":
    main()
