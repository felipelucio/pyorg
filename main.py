import os
import argparse
import configparser

from shared.config import Config, load_config, save_config, DEFAULT_ROOT, DEFAULT_CONFIG
import todo
import calendar_
import journal
import ledger
import wiki
import daemon

if __name__ == "__main__":
    c_file = os.path.join(os.path.expanduser(DEFAULT_ROOT), DEFAULT_CONFIG)
    parser = argparse.ArgumentParser(prog="org", description="Personal Organizer", exit_on_error=False)
    parser.add_argument('--config', default=c_file, help="Path to the user config file. Defaults to {}".format(c_file))
    subparsers = parser.add_subparsers(dest='command', metavar="", title="Commands", required=True)
    help_parser = subparsers.add_parser('help', help="help command")

    todo.register(subparsers)
    calendar_.register(subparsers)
    journal.register(subparsers)
    ledger.register(subparsers)
    wiki.register(subparsers)
    daemon.register(subparsers)

    try:
        args = parser.parse_args()
        load_config(args.config)
        args.func(args)
        save_config(args.config)
    # except AttributeError:
    #     parser.print_help()
    except argparse.ArgumentError:
        parser.print_help()
    