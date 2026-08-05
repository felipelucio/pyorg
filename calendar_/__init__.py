import argparse
import shared.config as config
from .calendar import Calendar, CalendarEvent


def register(subparsers):
    config.Config['calendar'] = {
        'root': 'calendar',
        'filename': 'cal_{year}.md',
        'create_until': '1 month',
    }

    config.Config['calendar.colors'] = {
        'clear': "\033[39m\033[49m",
        'finished': "\033[38;5;8m",
        'text': "\033[38;5;12m",
        'tags': "\033[38;5;141m",
        'context': "\033[38;5;40m",
        'custom': "\033[39m\033[49m",
        'id': "\033[39m\033[49m",
    }

    calendar_parser = subparsers.add_parser('calendar', aliases=['cal'], help='calendar command')
    cal_subparsers = calendar_parser.add_subparsers(dest='action', metavar="", required=True, title='actions')
    
    # add
    cal_add_parser = cal_subparsers.add_parser('add', help='add event')
    cal_add_parser.add_argument('event', nargs=1, help='Event information')
    cal_add_parser.set_defaults(func=cal_add)

    # delete
    cal_del_parser = cal_subparsers.add_parser('delete', help='delete event')
    cal_del_parser.add_argument("ids", nargs="+")
    cal_del_parser.set_defaults(func=cal_del)

    # list
    cal_list_parser = cal_subparsers.add_parser('list', help='list events')
    cal_list_parser.set_defaults(func=cal_list)

    # help
    help_parser = cal_subparsers.add_parser('help', help="this help")
    help_parser.add_argument('action_help', help="The desired action help")
    help_parser.set_defaults(func=cal_help({
        'add': cal_add_parser,
        'delete': cal_del_parser,
        'list': cal_list_parser,
    }))

def cal_help(actions_helps):
    def func(args):
        hlp = actions_helps.get(args.action_help)
        if hlp:
            hlp.print_help()
        else:
            print('Action "{}" not found'.format(args.action_help))
    return func

def cal_add(args):
    cal = Calendar.open(config.Config)
    reg = CalendarEvent.parse(args.event[0])
    if reg:
        cal.add(reg)
        cal.save(config.Config)

def cal_del(args):
    cal = Calendar.open(config.Config)
    cal.delete(args)
    cal.save(config.Config)

def cal_list(args):
    cal = Calendar.open(config.Config)
    for r in cal.list_events(args):
        print(r)

