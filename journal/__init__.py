import argparse

def register(subparsers):
    journal_parser = subparsers.add_parser('journal', aliases=['jor'])
    jor_subparsers = journal_parser.add_subparsers(dest='action')
    jor_today_parser = jor_subparsers.add_parser('today')
    jor_filter_parser = jor_subparsers.add_parser('filter')
    jor_edit_parser = jor_subparsers.add_parser('edit')

def exec(args: argparse.Namespace, config):
    print("journal", args.action)