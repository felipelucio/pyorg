import argparse

def register(subparsers):
    ledger_parser = subparsers.add_parser('ledger', aliases=['led'])
    led_subparsers = ledger_parser.add_subparsers(dest='action')
    led_add_parser = led_subparsers.add_parser('add')
    led_remove_parser = led_subparsers.add_parser('remove')
    led_balance_parser = led_subparsers.add_parser('balance')
    led_register_parser = led_subparsers.add_parser('register')
    led_accounts_parser = led_subparsers.add_parser('accounts')

def exec(args: argparse.Namespace, config):
    print("ledger", args.action)