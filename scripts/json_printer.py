"""Utility script to read a JSON file and print each object.

Usage:
    python scripts/json_printer.py path/to/file.json

The script expects the JSON file to contain either a list of JSON
objects or a JSON object whose values are the objects of interest.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Iterable, Mapping, MutableSequence

JsonType = MutableSequence[object] | Mapping[str, object]


def iter_objects(data: JsonType) -> Iterable[object]:
    """Yield printable objects from the loaded JSON data."""

    if isinstance(data, Mapping):
        # Yield values when a JSON object (dict) is provided.
        yield from data.values()
    elif isinstance(data, MutableSequence):
        for item in data:
            yield item
    else:
        # For scalars, just yield the value itself.
        yield data


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Read a JSON file and print each contained object.",
    )
    parser.add_argument(
        "json_file",
        type=Path,
        help="Path to the JSON file to read.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    json_path = args.json_file

    with json_path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    for index, obj in enumerate(iter_objects(data), start=1):
        print(f"Object {index}:")
        print(json.dumps(obj, indent=2, ensure_ascii=False))
        print("-" * 40)


if __name__ == "__main__":
    main()
