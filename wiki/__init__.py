import argparse

wiki_parser = None
def register(subparsers):
    global wiki_parser
    wiki_parser = subparsers.add_parser('wiki', help="wiki command")
    wiki_parser.set_defaults(cmd='wiki')

    wiki_subparsers = wiki_parser.add_subparsers(dest='action', metavar='', required=True, title='actions')

    # help
    help_parser = wiki_subparsers.add_parser('help', help="this help")

    # edit
    wiki_edit_parser = wiki_subparsers.add_parser('edit', help='edit wiki entry')

    # delete
    wiki_delete_parser = wiki_subparsers.add_parser('delete', help='delete wiki entry')

    # search
    wiki_search_parser = wiki_subparsers.add_parser('search', help='search wiki entries')

    # serve
    wiki_serve_parser = wiki_subparsers.add_parser('serve', help='serve wiki\'s html version')

def exec(args: dict, config):
    # ledger = cal.Calendar.open(config)
    match args['action']:
        case 'add':
            print("add")

        case 'help' | _:
            if wiki_parser:
                wiki_parser.print_help()