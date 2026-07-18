import argparse
from todo.todo import Todo, TodoRegister
import shared.config as config

def register(subparsers):
    config.Config['todo'] = {
        'root': 'todo',
        'filename': 'todo_{year}.md',
        'done_filename': 'done_{year}.md',
    }

    config.Config['todo.colors'] = {
        'clear': "\033[39m\033[49m",
        'finished': "\033[38;5;8m",
        'priority': "\033[39m\033[49m",
        'priority_A': "\033[38;5;196m",
        'priority_B': "\033[38;5;202m",
        'priority_C': "\033[38;5;220m",
        'priority_D': "\033[38;5;114m",
        'priority_E': "\033[38;5;82m",
        'finished_date': "\033[38;5;240m",
        'created_date': "\033[38;5;14m",
        'text': "\033[38;5;12m",
        'tags': "\033[38;5;141m",
        'context': "\033[38;5;40m",
        'due_date': "\033[38;5;11m",
        'custom': "\033[39m\033[49m",
        'id': "\033[39m\033[49m",
    }

    todo_parser = subparsers.add_parser('todo', help="todo command")
    todo_subparsers = todo_parser.add_subparsers(dest='action', metavar="", required=True, title="actions")

    # add
    add_parser = todo_subparsers.add_parser('add', help="add a todo register")
    add_parser.add_argument('register', nargs=1, help="Todo information")
    add_parser.set_defaults(func=todo_add)

    # finish
    end_parser = todo_subparsers.add_parser('finish', aliases=['check'], help="finish a todo register")
    end_parser.add_argument("ids", nargs="+")
    end_parser.set_defaults(func=todo_finish)
    
    # list
    list_parser = todo_subparsers.add_parser('list', help="list todo registers")
    list_parser.add_argument('-cds', help='Starting creation date')
    list_parser.add_argument('-cde', help='Ending creation date')
    list_parser.add_argument('-f', action='store_true', help='Show finished')
    list_parser.add_argument('-fo', action='store_true', help='Show finished only')
    list_parser.set_defaults(func=todo_list)
    
    # delete
    del_parser = todo_subparsers.add_parser('delete', help="delete a todo register")
    del_parser.add_argument("ids", nargs="+")
    del_parser.set_defaults(func=todo_delete)

    # help
    help_parser = todo_subparsers.add_parser('help', help="this help")
    help_parser.add_argument('action_help', help="The desired action help")
    help_parser.set_defaults(func=todo_help({
        'add': add_parser,
        'finish': end_parser,
        'list': list_parser,
        'delete': del_parser,
    }))


def todo_help(actions_helps):
    def func(args):
        hlp = actions_helps.get(args.action_help)
        if hlp:
            hlp.print_help()
        else:
            print('Action "{}" not found'.format(args.action_help))
    return func
            

def todo_add(args):
    todo = Todo.open(config.Config)
    reg = TodoRegister.parse(args.register[0])
    if reg:
        todo.add(reg)
        todo.save(config.Config)

def todo_finish(args):
    todo = Todo.open(config.Config)
    todo.finish(args)
    todo.save(config.Config)

def todo_list(args):
    todo = Todo.open(config.Config)
    for r in todo.list_registers(args):
        print(r)

def todo_delete(args):
    todo = Todo.open(config.Config)
    todo.delete(args)
    todo.save(config.Config)

