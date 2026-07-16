import argparse

journal_parser = None
def register(subparsers):
    global journal_parser
    journal_parser = subparsers.add_parser('journal', aliases=['jor'], help='journal command')
    journal_parser.set_defaults(cmd='journal')

    jor_subparsers = journal_parser.add_subparsers(dest='action', metavar='', required=True, title='actions')

    # help
    help_parser = jor_subparsers.add_parser('help', help="this help")

    # today
    jor_today_parser = jor_subparsers.add_parser('today', help='Open today file in default EDITOR')
    
    # search
    jor_search_parser = jor_subparsers.add_parser('search', help='Search journal entries')
    
    # edit
    jor_edit_parser = jor_subparsers.add_parser('edit', help='Edit a journal entry')


def exec(args: dict, config):
    # journal = cal.Calendar.open(config)
    match args['action']:
        case 'add':
            print("add")

        case 'help' | _:
            if journal_parser:
                journal_parser.print_help()