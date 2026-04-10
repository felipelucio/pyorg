import argparse

def register(subparsers):
    daemon_parser = subparsers.add_parser('daemon')

def exec(args: argparse.Namespace):
    print("daemon", args.action)