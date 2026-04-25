import argparse

def register(subparsers):
    daemon_parser = subparsers.add_parser('daemon')

def exec(args: dict, config):
    print("daemon", args['action'])