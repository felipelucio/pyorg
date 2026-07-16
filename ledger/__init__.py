import argparse

ledger_parser = None
def register(subparsers):
    global ledger_parser
    ledger_parser = subparsers.add_parser('ledger', aliases=['led'], help='ledger command')
    ledger_parser.set_defaults(cmd='ledger')
    
    led_subparsers = ledger_parser.add_subparsers(dest='action', metavar='', required=True, title='actions')
    
    # help
    help_parser = led_subparsers.add_parser('help', help="this help")

    # add
    led_add_parser = led_subparsers.add_parser('add', help='Add register')
    
    # remove
    led_remove_parser = led_subparsers.add_parser('remove', help='Remove register')
    
    # balance
    led_balance_parser = led_subparsers.add_parser('balance', help='Show balance')
    
    # register
    led_register_parser = led_subparsers.add_parser('register', help='Show full register')
    
    # accounts
    led_accounts_parser = led_subparsers.add_parser('accounts', help='Show accounts')

def exec(args: dict, config):
    # ledger = cal.Calendar.open(config)
    match args['action']:
        case 'add':
            print("add")

        case 'help' | _:
            if ledger_parser:
                ledger_parser.print_help()