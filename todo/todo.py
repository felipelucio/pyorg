import os
from dataclasses import dataclass
from uuid import uuid4
import re
from shared import dates

date_regexp = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
prior_regexp = re.compile(r"\([0-9A-Z]\)")
meta_regexp = re.compile(r"([a-z_\-]+):(.*)")


@dataclass
class TodoRegister:
    text: str
    tags: list[str]
    custom: dict[str, str]
    priority: str = ""
    due_date: str = ""
    context: str = ""
    created_date: str = ""
    finished_date: str = ""
    id: str = ""
    finished: bool = False

    def __post_init__(self):
        if not self.id:
            self.id = uuid4().hex

        if not self.created_date:
            self.created_date = dates.iso_year()

        if self.finished and not self.finished_date:
            self.finished_date = dates.iso_year()

    def hasTags(self, tags: list[str]) -> bool:
        return set(tags).issubset(self.tags)
    
    def serialize(self) -> str:
        txt = ""
        if self.finished:
            txt += "x "
        if self.priority:
            txt += "("+self.priority+") "
        if self.finished_date:
            txt += self.finished_date + " "
        if self.created_date:
            txt += self.created_date + " "
        txt += self.text + " "
        for t in self.tags:
            txt += "+" + t + " "
        if self.context:
            txt += self.context + " "
        if self.due_date:
            txt += "due:" + self.due_date + " "

        for k, v in self.custom.items():
            txt += "{}:{} ".format(k, v)
        if self.id:
            txt += "id:" + self.id

        return txt
    
    def display(self, config) -> str:
        txt = ""
        if self.finished:
            txt += "x "
        if self.priority:
            txt += "("+self.priority+") "
        if self.finished_date:
            txt += self.finished_date + " "
        if self.created_date:
            txt += self.created_date + " "
        txt += self.text + " "
        for t in self.tags:
            txt += "+" + t + " "
        if self.context:
            txt += self.context + " "
        if self.due_date:
            txt += "due:" + self.due_date + " "

        for k, v in self.custom.items():
            txt += "{}:{} ".format(k, v)
        if self.id:
            txt += "id:" + self.id

        return txt
    
    @classmethod
    def parse(cls, text: str) -> 'TodoRegister|None':
        finished = False
        created_date = ""
        txt = ""
        tags = []
        due_date = ""
        context = ""
        finished_date = ""
        id = ""
        priority = ""
        custom = {}
        
        tokens = text.split(" ")
        tid = 0
        if tokens[tid].lower() == 'x':
            finished = True
            tid += 1

        p_match = prior_regexp.match(tokens[tid])
        if p_match:
            priority = p_match.group(1)
            tid += 1

        if date_regexp.match(tokens[tid]):
            if date_regexp.match(tokens[tid+1]):
                finished_date = tokens[tid]
                created_date = tokens[tid+1]
                tid += 2
            else:
                created_date = tokens[tid]
                tid += 1
        
        for i in range(tid, len(tokens)):
            if tokens[i][0] == '@':
                tags.append(tokens[i][1:])
            elif tokens[i][0] == "+":
                context = tokens[i][1:]
            else:
                m = meta_regexp.match(tokens[i])
                if m:
                    if m.group(1) == 'due':
                        due_date = m.group(2)
                    elif m.group(1) == 'id':
                        id = m.group(2)
                    else:
                        custom[m.group(1)] = m.group(2)
                else:
                    txt += tokens[i]
            
            reg = TodoRegister(txt, tags, custom, priority, due_date, 
                               context, created_date, finished_date, id, finished)
            return reg

class Todo:
    def __init__(self, config):
        self.config = config
        self.registers = []

    def add(self, reg: TodoRegister):
        self.registers.append(reg)

    def remove(self, id: str):
        for r in self.registers:
            if r.id == id:
                self.registers.remove(r)
                break

    def save(self, config):
        files = self.file_names(config)
        todo_file = files[0]
        done_file = files[1]

        dir = os.path.dirname(todo_file)
        if not os.path.isdir(dir):
            os.makedirs(dir)
        
        with open(todo_file, 'w') as f:
            for t in self.registers:
                if not t.finished:
                    f.write(t.serialize())

        with open(done_file, 'w') as f:
            for t in self.registers:
                if t.finished:
                    f.write(t.serialize())

    def list_registers(self, args) -> list[str]:
        flist = []
        rlist = self.registers
        if args.created_date_ini:
            rlist = filter(lambda r: r.created_date >= args.created_date_ini, rlist)
        if args.created_date_end:
            rlist = filter(lambda r: r.created_date <= args.created_date_end, rlist)
        
        for r in self.registers:
            flist.append(r.display(self.config))
        return flist
    
    @classmethod
    def file_names(cls, config) -> list[str]:
        todo_file = os.path.join(config['shared']['root'], config['todo']['root'], config['todo']['filename'])
        done_file = os.path.join(config['shared']['root'], config['todo']['root'], config['todo']['done_filename'])
        todo_file = dates.parse(todo_file)
        done_file = dates.parse(done_file)
        return [os.path.expanduser(todo_file), os.path.expanduser(done_file)]

    @classmethod
    def parse_todo(cls, config) -> 'Todo':
        files = cls.file_names(config)
        todo_file = files[0]

        todo = Todo(config)
        if os.path.isfile(todo_file):
            with open(todo_file, 'r') as f:
                for line in f.readlines():
                    reg = TodoRegister.parse(line)
                    if reg:
                        todo.add(reg)
        return todo