import os
from dataclasses import dataclass
from shared.shortuuid import suid
import pathlib
import re
from shared import dates

date_regexp = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
prior_regexp = re.compile(r"\(([0-9A-Z])\)")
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
            self.id = suid()

        if not self.created_date:
            self.created_date = dates.iso_year()

        if self.finished and not self.finished_date:
            self.finished_date = dates.iso_year()

    def hasTags(self, tags: list[str]) -> bool:
        return set(tags).issubset(self.tags)
    
    def serialize(self) -> str:
        txt = []
        if self.finished:
            txt.append("x")
        if self.priority:
            txt.append("("+self.priority+")")
        if self.finished_date:
            txt.append(self.finished_date)
        if self.created_date:
            txt.append(self.created_date)
        txt.append(self.text)
        for t in self.tags:
            txt.append("+" + t)
        if self.context:
            txt.append("@" + self.context)
        if self.due_date:
            txt.append("due:" + self.due_date)

        for k, v in self.custom.items():
            txt.append("{}:{}".format(k, v))
        if self.id:
            txt.append("id:" + self.id)
        txt.append("\n")
        return " ".join(txt)
    
    def display(self, config) -> str:
        txt = []
        cls = config['todo.colors']['clear']
        c = ""
        c2 = ""
        if self.finished:
            txt.append(config['todo.colors']['finished']+"x")
        else:
            txt.append(" ")
        
        if self.priority:
            if not self.finished:
                c = config['todo.colors'].get('priority_'+self.priority)
                if not c:
                    c = config['todo.colors']['priority']
            txt.append(c+"("+self.priority+")")
        else:
            txt.append("   ")

        if self.finished_date:
            c = ""
            if not self.finished:
                c = config['todo.colors']['finished_date']
            txt.append(c+self.finished_date)
        else:
            txt.append("          ")
        
        if self.created_date:
            c = ""
            if not self.finished:
                c = config['todo.colors']['created_date']
            txt.append(c+self.created_date)
        else:
            txt.append("          ")

        c = ""
        c2 = ""
        if not self.finished:
            c = config['todo.colors']['text']
            c2 = cls
        txt.append(c+self.text+c2)

        for t in self.tags:
            c = ""
            c2 = ""
            if not self.finished:
                c = config['todo.colors']['tags']
                c2 = cls
            txt.append(c+"+" + t + c2)

        if self.context:
            c = ""
            c2 = ""
            if not self.finished:
                c = config['todo.colors']['context']
                c2 = cls
            txt.append(c+"@" + self.context+c2)

        if self.due_date:
            c = ""
            c2 = ""
            if not self.finished:
                c = config['todo.colors']['due_date']
                c2 = cls
            txt.append(c+"due:" + self.due_date+c2)

        for k, v in self.custom.items():
            c = ""
            c2 = ""
            if not self.finished:
                c = config['todo.colors'].get('custom_'+k)
                if not c:
                    c = config['todo.colors']['custom']
                c2 = cls
            txt.append(c+"{}:{} ".format(k, v)+c2)

        if self.id:
            c = ""
            c2 = ""
            if not self.finished:
                c = config['todo.colors']['id']
                c2 = cls
            txt.append(c+"id:" + self.id+c2)

        return " ".join(txt)+cls
    
    @classmethod
    def parse(cls, text: str) -> 'TodoRegister|None':
        finished = False
        created_date = ""
        txt = []
        tags = []
        due_date = ""
        context = ""
        finished_date = ""
        id = ""
        priority = ""
        custom = {}
        
        tokens = text.split(" ")
        tokens = map(lambda t: t.strip(), tokens)
        tokens = list(filter(lambda t: len(t) > 0, tokens))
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
                context = tokens[i][1:].strip()
            elif tokens[i][0] == "+":
                tags.append(tokens[i][1:].strip())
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
                    txt.append(tokens[i].strip())
            
        reg = TodoRegister(" ".join(txt), tags, custom, priority, due_date, 
                               context, created_date, finished_date, id, finished)
        return reg

class Todo:
    def __init__(self, config):
        self.config = config
        self.registers: list[TodoRegister] = []

    def add(self, reg: TodoRegister):
        self.registers.append(reg)

    def finish(self, args):
        for arg_id in args.ids:
            found = False
            arg_id = arg_id.replace('id:', '', 1)
            for r in self.registers:
                if arg_id == r.id:
                    r.finished = True
                    r.finished_date = dates.iso_year()
                    found = True
                    print("{} finished".format(arg_id))
                    break
            if not found:
                print("{} not found".format(arg_id))

    def delete(self, args):
        for arg_id in args.ids:
            found = False
            arg_id = arg_id.replace('id:', '', 1)
            for r in self.registers:
                if arg_id == r.id:
                    self.registers.remove(r)
                    found = True
                    print("{} deleted".format(arg_id))
                    break
            if not found:
                print("{} not found".format(arg_id))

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
        # creation date start
        if args.cds:
            rlist = filter(lambda r: r.created_date >= args.cds, rlist)
        # creation date end
        if args.cde:
            rlist = filter(lambda r: r.created_date <= args.cde, rlist)
        
        # finished only
        if args.fo:
            rlist = filter(lambda r: r.finished, rlist)
        # only finished (default)
        elif not args.f:
            rlist = filter(lambda r: not r.finished, rlist)
        
        for r in rlist:
            flist.append(r.display(self.config))
        return flist
    
    @classmethod
    def file_names(cls, config) -> list[str]:
        root = pathlib.Path(config['shared']['root'])
        todo_file = os.path.join(root, config['todo']['root'], config['todo']['filename'])
        done_file = os.path.join(root, config['todo']['root'], config['todo']['done_filename'])
        todo_file = dates.parse(todo_file)
        done_file = dates.parse(done_file)
        return [os.path.expanduser(todo_file), os.path.expanduser(done_file)]

    @classmethod
    def open(cls, config) -> 'Todo':
        files = cls.file_names(config)
        todo_file = files[0]
        done_file = files[1]

        todo = cls(config)
        if os.path.isfile(todo_file):
            with open(todo_file, 'r') as f:
                for line in f.readlines():
                    reg = TodoRegister.parse(line)
                    if reg:
                        todo.add(reg)
        
        if os.path.isfile(done_file):
            with open(done_file, 'r') as f:
                for line in f.readlines():
                    reg = TodoRegister.parse(line)
                    if reg:
                        todo.add(reg)
        return todo