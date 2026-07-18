import argparse
import shared.config as config
from . import calendar as cal

def register(subparsers):
    config.Config['calendar'] = {
        'root': 'calendar',
        'filename': 'cal_{year}.md',
        'create_until': '1 month',
    }

    calendar_parser = subparsers.add_parser('calendar', aliases=['cal'], help='calendar command')
    cal_subparsers = calendar_parser.add_subparsers(dest='action', metavar="", required=True, title='actions')
    
    # help
    help_parser = cal_subparsers.add_parser('help', help="this help")
    help_parser.set_defaults(func=cal_help)

    # add
    cal_add_parser = cal_subparsers.add_parser('add', help='add event')
    cal_add_parser.set_defaults(func=cal_add)

    # delete
    cal_del_parser = cal_subparsers.add_parser('delete', help='delete event')
    cal_del_parser.set_defaults(func=cal_del)

    # list
    cal_list_parser = cal_subparsers.add_parser('list', help='list events')
    cal_list_parser.set_defaults(func=cal_list)

def cal_help(args):
    print("help")

def cal_add(args):
    print("add")

def cal_del(args):
    print("del")

def cal_list(args):
    print("list")

