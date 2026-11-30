import argparse
import sys
from collections.abc import Sequence

from utilkit import __version__
from utilkit.dates import days_between, parse_date
from utilkit.text import slugify, word_count


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="utilkit", description="Shared helper commands."
    )
    parser.add_argument(
        "--version", action="version", version=f"utilkit {__version__}"
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    slug = subparsers.add_parser("slugify", help="turn text into a URL slug")
    slug.add_argument("text")

    words = subparsers.add_parser("words", help="count words in text")
    words.add_argument("text")

    between = subparsers.add_parser(
        "days-between", help="days between two YYYY-MM-DD dates"
    )
    between.add_argument("start")
    between.add_argument("end")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "slugify":
        print(slugify(args.text))
    elif args.command == "words":
        print(word_count(args.text))
    else:
        try:
            start = parse_date(args.start)
            end = parse_date(args.end)
        except ValueError as error:
            print(f"error: {error}", file=sys.stderr)
            return 2
        print(days_between(start, end))
    return 0
