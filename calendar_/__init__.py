import argparse
from . import calendar as cal

def register(subparsers):
    calendar_parser = subparsers.add_parser('calendar', aliases=['cal'])
    cal_subparsers = calendar_parser.add_subparsers(dest='action')

    # add
    cal_add_parser = cal_subparsers.add_parser('add')

    # delete
    cal_del_parser = cal_subparsers.add_parser('delete')

    # list
    cal_list_parser = cal_subparsers.add_parser('list')

def exec(args: dict, config):
    todo = cal.Calendar.open(config)
    match args['action']:
        case 'add':
            print("add")