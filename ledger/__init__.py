import argparse
import shared.config as config

def register(subparsers):
    config.Config['ledger'] = {}

    ledger_parser = subparsers.add_parser('ledger', aliases=['led'], help='ledger command')
    led_subparsers = ledger_parser.add_subparsers(dest='action', metavar='', required=True, title='actions')
    
    # help
    help_parser = led_subparsers.add_parser('help', help="this help")
    help_parser.set_defaults(func=led_help)

    # add
    led_add_parser = led_subparsers.add_parser('add', help='Add register')
    led_add_parser.set_defaults(func=led_add)
    
    # remove
    led_remove_parser = led_subparsers.add_parser('remove', help='Remove register')
    led_remove_parser.set_defaults(func=led_remove)
    
    # balance
    led_balance_parser = led_subparsers.add_parser('balance', help='Show balance')
    led_balance_parser.set_defaults(func=led_balance)
    
    # register
    led_register_parser = led_subparsers.add_parser('register', help='Show full register')
    led_register_parser.set_defaults(func=led_register)
    
    # accounts
    led_accounts_parser = led_subparsers.add_parser('accounts', help='Show accounts')
    led_accounts_parser.set_defaults(func=led_accounts)

def led_help(args):
    print("help")

def led_add(args):
    print("add")

def led_remove(args):
    print("remove")

def led_balance(args):
    print("balance")

def led_register(args):
    print("register")

def led_accounts(args):
    print("accounts")