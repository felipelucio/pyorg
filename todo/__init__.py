import argparse
from todo.todo import Todo, TodoRegister

def register(subparsers):
    todo_parser = subparsers.add_parser('todo')
    todo_subparsers = todo_parser.add_subparsers(dest='action')
    
    # add
    add_parser = todo_subparsers.add_parser('add')
    add_parser.add_argument('register')

    # check
    end_parser = todo_subparsers.add_parser('finish', aliases=['check'])
    
    # list
    list_parser = todo_subparsers.add_parser('list')
    list_parser.add_argument('--created_date_ini', '-cdi')
    list_parser.add_argument('--created_date_end', '-cde')
    
    # delete
    del_parser = todo_subparsers.add_parser('delete')

def exec(args: argparse.Namespace, config):
    todo = Todo.parse_todo(config)
    match args.action:
        case 'add':
            reg = TodoRegister.parse(args.register)
            if reg:
                todo.add(reg)
                todo.save(config)
        case 'list':
            for r in todo.list_registers(args):
                print(r)
