import argparse
import shared.config as config

def register(subparsers):
    config.Config['wiki'] = {}

    wiki_parser = subparsers.add_parser('wiki', help="wiki command")
    wiki_subparsers = wiki_parser.add_subparsers(dest='action', metavar='', required=True, title='actions')

    # help
    help_parser = wiki_subparsers.add_parser('help', help="this help")
    help_parser.set_defaults(func=wiki_help)

    # edit
    wiki_edit_parser = wiki_subparsers.add_parser('edit', help='edit wiki entry')
    wiki_edit_parser.set_defaults(func=wiki_edit)

    # delete
    wiki_delete_parser = wiki_subparsers.add_parser('delete', help='delete wiki entry')
    wiki_delete_parser.set_defaults(func=wiki_delete)

    # search
    wiki_search_parser = wiki_subparsers.add_parser('search', help='search wiki entries')
    wiki_search_parser.set_defaults(func=wiki_search)

    # serve
    wiki_serve_parser = wiki_subparsers.add_parser('serve', help='serve wiki\'s html version')
    wiki_serve_parser.set_defaults(func=wiki_serve)

def wiki_help(args):
    print("help")

def wiki_edit(args):
    print("edit")

def wiki_delete(args):
    print("delete")

def wiki_search(args):
    print("search")

def wiki_serve(args):
    print("serve")