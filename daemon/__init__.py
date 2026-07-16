import argparse

daemon_parser = None
def register(subparsers):
    global daemon_parser
    daemon_parser = subparsers.add_parser('daemon', help='daemon command')
    daemon_parser.set_defaults(cmd='daemon')

    daemon_subparsers = daemon_parser.add_subparsers(dest='action', metavar='', required=True, title='actions')

    # help
    help_parser = daemon_subparsers.add_parser('help', help="this help")


def exec(args: dict, config):
    # ledger = cal.Calendar.open(config)
    match args['action']:
        case 'add':
            print("add")

        case 'help' | _:
            if daemon_parser:
                daemon_parser.print_help()