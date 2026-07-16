import argparse
from todo.todo import Todo, TodoRegister

todo_parser = None
def register(subparsers):
    global todo_parser
    todo_parser = subparsers.add_parser('todo', help="todo command")
    todo_parser.set_defaults(cmd='todo')
    todo_parser.add_argument('-cdi', help='Starting creation date')
    todo_parser.add_argument('-cde', help='Ending creation date')
    todo_subparsers = todo_parser.add_subparsers(dest='action', metavar="", required=True, title="actions")
    
    # help
    help_parser = todo_subparsers.add_parser('help', help="this help")

    # add
    add_parser = todo_subparsers.add_parser('add', help="add a todo register")
    add_parser.add_argument('register')

    # finish
    end_parser = todo_subparsers.add_parser('finish', aliases=['check'], help="finish a todo register")
    end_parser.add_argument("id", nargs="+")
    
    # list
    list_parser = todo_subparsers.add_parser('list', help="list todo registers")
    list_parser.add_argument("--finished", "-f", action='store_true')
    
    # delete
    del_parser = todo_subparsers.add_parser('delete', help="delete a todo register")
    del_parser.add_argument("id", nargs="+")

def _print_list(todo: Todo, args):
    for r in todo.list_registers(args):
        print(r)

def exec(args: dict, config):
    todo = Todo.open(config)
    match args['action']:
        case 'add':
            reg = TodoRegister.parse(args['register'])
            if reg:
                todo.add(reg)
                todo.save(config)
            if config['todo']['list_on_add']:
                _print_list(todo, args)

        case 'list':
            _print_list(todo, args)

        case 'finish':
            todo.finish(args)
            todo.save(config)
            if config['todo']['list_on_finish']:
                todo = Todo.open(config)
                _print_list(todo, args)

        case 'delete':
            todo.delete(args)
            todo.save(config)
            if config['todo']['list_on_delete']:
                todo = Todo.open(config)
                _print_list(todo, args)

        case 'help' | _:
            if todo_parser:
                todo_parser.print_help()
