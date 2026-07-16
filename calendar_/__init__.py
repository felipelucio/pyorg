import argparse
from . import calendar as cal

calendar_parser = None
def register(subparsers):
    global calendar_parser
    calendar_parser = subparsers.add_parser('calendar', aliases=['cal'], help='calendar command')
    calendar_parser.set_defaults(cmd='calendar')

    cal_subparsers = calendar_parser.add_subparsers(dest='action', metavar="", required=True, title='actions')
    
    # help
    help_parser = cal_subparsers.add_parser('help', help="this help")

    # add
    cal_add_parser = cal_subparsers.add_parser('add', help='add event')

    # delete
    cal_del_parser = cal_subparsers.add_parser('delete', help='delete event')

    # list
    cal_list_parser = cal_subparsers.add_parser('list', help='list events')

def exec(args: dict, config):
    calendar = cal.Calendar.open(config)
    match args['action']:
        case 'add':
            print("add")

        case 'help' | _:
            if calendar_parser:
                calendar_parser.print_help()