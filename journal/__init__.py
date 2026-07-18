import argparse
import shared.config as config

def register(subparsers):
    config.Config['journal'] = {}

    journal_parser = subparsers.add_parser('journal', aliases=['jor'], help='journal command')
    jor_subparsers = journal_parser.add_subparsers(dest='action', metavar='', required=True, title='actions')

    # help
    help_parser = jor_subparsers.add_parser('help', help="this help")
    help_parser.set_defaults(func=journal_help)

    # today
    jor_today_parser = jor_subparsers.add_parser('today', help='Open today file in default EDITOR')
    jor_today_parser.set_defaults(func=journal_today)
    
    # search
    jor_search_parser = jor_subparsers.add_parser('search', help='Search journal entries')
    jor_search_parser.set_defaults(func=journal_search)
    
    # edit
    jor_edit_parser = jor_subparsers.add_parser('edit', help='Edit a journal entry')
    jor_edit_parser.set_defaults(func=journal_edit)


def journal_help(args):
    print("help")

def journal_today(args):
    print("today")

def journal_search(args):
    print("search")

def journal_edit(args):
    print("edit")