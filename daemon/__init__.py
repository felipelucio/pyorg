import argparse
import shared.config as config

def register(subparsers):
    config.Config['daemon'] = {}

    daemon_parser = subparsers.add_parser('daemon', help='daemon command')
    daemon_subparsers = daemon_parser.add_subparsers(dest='action', metavar='', required=True, title='actions')

    # help
    help_parser = daemon_subparsers.add_parser('help', help="this help")
    help_parser.set_defaults(func=daemon_help)

def daemon_help(args):
    print("help")