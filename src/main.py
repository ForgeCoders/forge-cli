#!/usr/bin/env python3

import argparse


def main():
    parser = argparse.ArgumentParser(
        description="Forge CLI for the ForgeCoders community"
    )
    commands = parser.add_subparsers(title="commands", dest="command")
    commands.add_parser("help", help="Show available commands and options")
    args = parser.parse_args()

    if args.command == "help":
        parser.print_help()
        return

    print("Welcome to Forge CLI!")
    print("Build. Learn. Share.")


if __name__ == "__main__":
    main()
