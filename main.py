import os
import argparse
import configparser

import todo
import calendar
import journal
import ledger
import wiki
import daemon

DEFAULT_CONFIG = os.path.expanduser( '~/.organizer/config.ini' )

config = configparser.ConfigParser()
config['shared'] = {}
config['todo'] = {}
config['calendar'] = {}
config['journal'] = {}
config['ledger'] = {}
config['wiki'] = {}
config['daemon'] = {}


def load_config(config: configparser.ConfigParser, path: str) -> None:
    if os.path.isfile(path):
        with open(path, 'r') as f:
            config.read_file(f)
    else:
        save_config(config, path)

def save_config(config: configparser.ConfigParser, path: str) -> None:
    with open(path, 'w') as f:
        config.write(f)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(prog="org")
    parser.add_argument('--config', default=DEFAULT_CONFIG)
    subparsers = parser.add_subparsers(dest='cmd')

    todo.register(subparsers)
    calendar.register(subparsers)
    journal.register(subparsers)
    ledger.register(subparsers)
    wiki.register(subparsers)
    daemon.register(subparsers)

    args = parser.parse_args()
    load_config(config, args.config)
    match args.cmd:
        case 'todo':
            todo.exec(args, config)
        case 'calendar' | 'cal':
            calendar.exec(args, config)
        case 'journal' | 'jor':
            journal.exec(args, config)
        case 'ledger' | 'led':
            ledger.exec(args, config)
        case 'wiki':
            wiki.exec(args, config)
        case 'daemon':
            daemon.exec(args, config)