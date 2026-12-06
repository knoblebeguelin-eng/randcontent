"""Command-line interface for randcontent."""

from __future__ import annotations

import argparse
import random
import sys

from randcontent import __version__
from randcontent.generate import (
    MAX_COUNT,
    generate_names,
    generate_records,
    generate_text,
    records_to_csv,
    records_to_json,
)


def _positive_int(value: str) -> int:
    try:
        number = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("expected an integer") from exc
    if number < 1:
        raise argparse.ArgumentTypeError("must be at least 1")
    if number > MAX_COUNT:
        raise argparse.ArgumentTypeError(f"must be at most {MAX_COUNT}")
    return number


def build_parser() -> argparse.ArgumentParser:
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument(
        "--seed",
        type=int,
        default=None,
        help="Integer seed. The same seed and options print the same output.",
    )

    parser = argparse.ArgumentParser(
        prog="randcontent",
        description=(
            "Generate random names, short text snippets, and simple data samples."
        ),
        epilog=(
            "examples:\n"
            "  randcontent names --count 5\n"
            "  randcontent text --count 2 --sentences 3\n"
            "  randcontent data --format csv --count 10 --seed 1"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"randcontent {__version__}",
    )
    subcommands = parser.add_subparsers(dest="command", required=True)

    names = subcommands.add_parser(
        "names",
        parents=[common],
        help="Print random personal names",
        description="Print random personal names, one per line.",
    )
    names.add_argument(
        "-n",
        "--count",
        type=_positive_int,
        default=1,
        help=f"How many names to print (1-{MAX_COUNT}, default: 1)",
    )
    names.add_argument(
        "--style",
        choices=("full", "first", "last"),
        default="full",
        help="Name style: full (first and last), first, or last (default: full)",
    )

    text = subcommands.add_parser(
        "text",
        parents=[common],
        help="Print short text snippets",
        description="Print short text snippets, separated by a blank line.",
    )
    text.add_argument(
        "-n",
        "--count",
        type=_positive_int,
        default=1,
        help=f"How many snippets to print (1-{MAX_COUNT}, default: 1)",
    )
    text.add_argument(
        "-s",
        "--sentences",
        type=_positive_int,
        default=2,
        help=f"Sentences in each snippet (1-{MAX_COUNT}, default: 2)",
    )

    data = subcommands.add_parser(
        "data",
        parents=[common],
        help="Print sample records as JSON or CSV",
        description=(
            "Print sample records with id, name, email, city, joined, "
            "active, and score."
        ),
    )
    data.add_argument(
        "-n",
        "--count",
        type=_positive_int,
        default=5,
        help=f"How many records to print (1-{MAX_COUNT}, default: 5)",
    )
    data.add_argument(
        "-f",
        "--format",
        choices=("json", "csv"),
        default="json",
        help="Output format (default: json)",
    )
    data.add_argument(
        "--compact",
        action="store_true",
        help="Print JSON on one line. Ignored for CSV.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    rng = random.Random(args.seed) if args.seed is not None else random.Random()

    if args.command == "names":
        lines = generate_names(args.count, style=args.style, rng=rng)
        print("\n".join(lines))
    elif args.command == "text":
        snippets = generate_text(args.count, sentences=args.sentences, rng=rng)
        print("\n\n".join(snippets))
    elif args.command == "data":
        records = generate_records(args.count, rng=rng)
        if args.format == "json":
            indent = None if args.compact else 2
            print(records_to_json(records, indent=indent))
        else:
            sys.stdout.write(records_to_csv(records))
    else:
        parser.error(f"unknown command {args.command!r}")
    return 0
