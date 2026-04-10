import argparse

def register(subparsers):
    calendar_parser = subparsers.add_parser('calendar', aliases=['cal'])
    cal_subparsers = calendar_parser.add_subparsers(dest='action')
    cal_add_parser = cal_subparsers.add_parser('add')
    cal_del_parser = cal_subparsers.add_parser('delete')
    cal_filter_parser = cal_subparsers.add_parser('filter')

def exec(args: argparse.Namespace):
    print("calendar", args.action)