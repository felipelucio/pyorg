import argparse
from todo.todo import Todo, TodoRegister

def register(subparsers):
    todo_parser = subparsers.add_parser('todo')
    todo_parser.add_argument('--created_date_ini', '-cdi')
    todo_parser.add_argument('--created_date_end', '-cde')
    todo_subparsers = todo_parser.add_subparsers(dest='action')
    
    # add
    add_parser = todo_subparsers.add_parser('add')
    add_parser.add_argument('register')

    # finish
    end_parser = todo_subparsers.add_parser('finish', aliases=['check'])
    end_parser.add_argument("id", nargs="+")
    
    # list
    list_parser = todo_subparsers.add_parser('list')
    list_parser.add_argument("--finished", "-f", action='store_true')
    
    # delete
    del_parser = todo_subparsers.add_parser('delete')
    del_parser.add_argument("id", nargs="+")

def _print_list(todo, args):
    for r in todo.list_registers(args):
        print(r)

def exec(args: dict, config):
    todo = Todo.parse_todo(config)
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
                todo = Todo.parse_todo(config)
                _print_list(todo, args)

        case 'delete':
            todo.delete(args)
            todo.save(config)
            if config['todo']['list_on_delete']:
                todo = Todo.parse_todo(config)
                _print_list(todo, args)
