from __future__ import annotations

import argparse

from .commands.export import register_export


def build_parser():

    parser = argparse.ArgumentParser(
        prog="cloudtrail",
        description="AWS Permission Analyzer CloudTrail SDK",
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True,
    )

    register_export(subparsers)

    return parser


def main():

    parser = build_parser()

    args = parser.parse_args()

    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
