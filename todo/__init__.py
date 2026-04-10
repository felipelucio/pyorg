import argparse

def register(subparsers):
    todo_parser = subparsers.add_parser('todo')
    todo_subparsers = todo_parser.add_subparsers(dest='action')
    todo_add_parser = todo_subparsers.add_parser('add')
    todo_end_parser = todo_subparsers.add_parser('finish', aliases=['check'])
    todo_filter_parser = todo_subparsers.add_parser('filter')
    todo_del_parser = todo_subparsers.add_parser('delete')

def exec(args: argparse.Namespace, config):
    print("todo", args.action)