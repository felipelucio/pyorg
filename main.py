import os
import argparse
import configparser

import todo
import calendar_
import journal
import ledger
import wiki
import daemon

DEFAULT_ROOT = '~/.organizer/'
DEFAULT_CONFIG = 'config.ini'

config = configparser.ConfigParser()
config['shared'] = {
    'root': DEFAULT_ROOT,
}

config['todo'] = {
    'root': 'todo',
    'filename': 'todo_{year}.md',
    'done_filename': 'done_{year}.md',
    'list_on_add': "True",
    'list_on_finish': "True",
    'list_on_delete': "True",
}
config['todo.colors'] = {
    'clear': "\033[39m\033[49m",
    'finished': "\033[38;5;8m",
    'priority': "\033[39m\033[49m",
    'priority_A': "\033[38;5;196m",
    'priority_B': "\033[38;5;202m",
    'priority_C': "\033[38;5;220m",
    'priority_D': "\033[38;5;114m",
    'priority_E': "\033[38;5;82m",
    'finished_date': "\033[38;5;240m",
    'created_date': "\033[38;5;14m",
    'text': "\033[38;5;12m",
    'tags': "\033[38;5;141m",
    'context': "\033[38;5;40m",
    'due_date': "\033[38;5;11m",
    'custom': "\033[39m\033[49m",
    'id': "\033[39m\033[49m",
}

config['calendar'] = {
    'root': 'calendar',
    'filename': 'cal_{year}.md',
    'create_until': '1 month',
}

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
    base = os.path.dirname(path)
    if not os.path.isdir(base):
        os.makedirs(base)

    with open(path, 'w') as f:
        config.write(f)

if __name__ == "__main__":
    c_file = os.path.join(os.path.expanduser(DEFAULT_ROOT), DEFAULT_CONFIG)
    parser = argparse.ArgumentParser(prog="org", description="Personal Organizer")
    parser.add_argument('--config', default=c_file)
    subparsers = parser.add_subparsers(dest='command', metavar="", title="Commands", required=True)
    help_parser = subparsers.add_parser('help', help="help command")
    help_parser.add_argument("args")
    help_parser.set_defaults(cmd='help')

    todo.register(subparsers)
    calendar_.register(subparsers)
    journal.register(subparsers)
    ledger.register(subparsers)
    wiki.register(subparsers)
    daemon.register(subparsers)

    args = vars(parser.parse_args())
    load_config(config, args['config'])
    match args.get('command'):
        case 'todo':
            todo.exec(args, config)
        case 'calendar' | 'cal':
            calendar_.exec(args, config)
        case 'journal' | 'jor':
            journal.exec(args, config)
        case 'ledger' | 'led':
            ledger.exec(args, config)
        case 'wiki':
            wiki.exec(args, config)
        case 'daemon':
            daemon.exec(args, config)
        case 'help':
            print("Use `{} help` to command usage".format(args.get('args')))