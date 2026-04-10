import argparse

def register(subparsers):
    wiki_parser = subparsers.add_parser('wiki')
    wiki_subparsers = wiki_parser.add_subparsers(dest='action')
    wiki_edit_parser = wiki_subparsers.add_parser('edit')
    wiki_search_parser = wiki_subparsers.add_parser('search')
    wiki_serve_parser = wiki_subparsers.add_parser('serve')

def exec(args: argparse.Namespace, config):
    print("wiki", args.action)