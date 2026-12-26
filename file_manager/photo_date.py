import argparse
import csv
import re
import sys
from collections import Counter
from dataclasses import dataclass, asdict
from datetime import datetime
from pathlib import Path

@dataclass
class FileInfo:
    path: str
    folder: str
    name: str
    stem: str
    extension: str
    size_bytes: int
    source: str
    date_from_name: str  # ISO format, or "" if none found
    pattern: str         # which pattern matched, for debugging


def extract_date(stem: str) -> tuple[datetime | None, str]:
    return None, ""


def detect_source(stem: str) -> str:
    upper = stem.upper()
    if "-WA" in upper:
        return "WhatsApp"
    # Longest prefixes first so DSCN beats DSC.
    for prefix in sorted(SOURCE_PREFIXES, key=len, reverse=True):
        if upper.startswith(prefix):
            return SOURCE_PREFIXES[prefix]
    return "unknown"


def analyse_file(path: Path) -> FileInfo:
    dt, pattern = extract_date(path.stem)
    return FileInfo(
        path=str(path),
        folder=str(path.parent),
        name=path.name,
        stem=path.stem,
        extension=path.suffix.lower().lstrip("."),
        size_bytes=path.stat().st_size,
        source=detect_source(path.stem),
        date_from_name=dt.isoformat(sep=" ") if dt else "",
        pattern=pattern,
    )


def traverse(root: Path, extensions: set[str] | None = None):
    """Yield FileInfo for every file under root (recursively)."""
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if extensions and path.suffix.lower().lstrip(".") not in extensions:
            continue
        try:
            yield analyse_file(path)
        except OSError as exc:  # permission denied, broken link, etc.
            print(f"Skipping {path}: {exc}", file=sys.stderr)


def print_summary(files: list[FileInfo]) -> None:
    dated = [f for f in files if f.date_from_name]
    print(f"\nFiles scanned : {len(files)}")
    print(f"With a date   : {len(dated)}")
    print(f"Without a date: {len(files) - len(dated)}")

    if dated:
        dates = sorted(f.date_from_name for f in dated)
        print(f"Date range    : {dates[0]}  ->  {dates[-1]}")
        years = Counter(d[:4] for d in dates)
        print("\nBy year:")
        for year, count in sorted(years.items()):
            print(f"  {year}: {count}")

    print("\nBy extension:")
    for ext, count in Counter(f.extension or "(none)" for f in files).most_common():
        print(f"  {ext:10} {count}")

    print("\nBy source:")
    for src, count in Counter(f.source for f in files).most_common():
        print(f"  {src:15} {count}")

    undated = [f for f in files if not f.date_from_name]
    if undated:
        print("\nExamples of files with no date in the name:")
        for f in undated[:10]:
            print(f"  {f.path}")


def write_csv(files: list[FileInfo], out: Path) -> None:
    with out.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(FileInfo.__dataclass_fields__))
        writer.writeheader()
        writer.writerows(asdict(f) for f in files)
    print(f"\nCSV report written to {out}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Analyse file names in a directory tree.")
    parser.add_argument("directory", type=Path, help="root directory to scan")
    parser.add_argument("--csv", type=Path, help="write a per-file report to this CSV")
    parser.add_argument("--ext", help="comma-separated extensions to include, e.g. jpg,png,mp4")
    args = parser.parse_args()

    if not args.directory.is_dir():
        print(f"Not a directory: {args.directory}", file=sys.stderr)
        return 1

    extensions = {e.strip().lower().lstrip(".") for e in args.ext.split(",")} if args.ext else None
    files = list(traverse(args.directory, extensions))

    print_summary(files)
    if args.csv:
        write_csv(files, args.csv)
    return 0


if __name__ == "__main__":
    sys.exit(main())
