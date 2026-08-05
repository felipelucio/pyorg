import os, pathlib
import re
from dataclasses import dataclass
from enum import IntEnum, auto
from datetime import datetime
from shared import dates
from shared.shortuuid import suid


date_regexp = re.compile(r'^(?:(?P<year>\d{4})(?:\-(?P<month>\d{2})?)?(?:\-(?P<day>\d{2})?)?)(?: \w(?P<week>\d{2})?)?(?: (?P<weekday>\w{3})?)?$')
hour_regexp = re.compile(r'^([\d\-\:]+)')
tag_regexp = re.compile(r'\+(\S+)')
context_regexp = re.compile(r'@(\S+)')
custom_regexp = re.compile(r'(\S+)\:(\S+)')


def parse_hour_range(dt_str: str) -> tuple[int, int, int, int]:
    hr_ini = ""
    min_ini = ""
    hr_end = ""
    min_end = ""

    hr_parts = dt_str.split('-')
    if len(hr_parts) > 1:
        hr_ini_part = hr_parts[0]
        hr_end_part = hr_parts[1]
    else:
        hr_ini_part = hr_parts[0]
        hr_end_part = ""

    hr_min_ini = hr_ini_part.split(":")
    if len(hr_min_ini) > 1:
        hr_ini = hr_min_ini[0]
        min_ini = hr_min_ini[1]
    else:
        if len(hr_min_ini[0]) >= 4:
            hr_ini = hr_min_ini[0][:2]
            min_ini = hr_min_ini[0][2:4]
        elif len(hr_min_ini[0]) > 0:
            hr_ini = hr_min_ini[0][:2]
            min_ini = hr_min_ini[0][2:]
        
    hr_min_end = hr_end_part.split(":")
    if len(hr_min_end) > 1:
        hr_end = hr_min_end[0]
        min_end = hr_min_end[1]
    else:
        if len(hr_min_end[0]) >= 4:
            hr_end = hr_min_end[0][:2]
            min_end = hr_min_end[0][2:4]
        elif len(hr_min_end[0]) > 0:
            hr_end = hr_min_end[0][:2]
            min_end = hr_min_end[0][2:]

    if hr_ini.isdigit():
        hr_ini = int(hr_ini)
        if hr_ini < 0 or hr_ini > 23:
            hr_ini = -1
    else:
        hr_ini = -1
    
    if min_ini.isdigit():
        min_ini = int(min_ini)
        if min_ini < 0 or min_ini > 59:
            min_ini = -1
    else:
        min_ini = -1

    if hr_end.isdigit():
        hr_end = int(hr_end)
        if hr_end < 0 or hr_end > 23:
            hr_end = -1
    else:
        hr_end = -1

    if min_end.isdigit():
        min_end = int(min_end)
        if min_end < 0 or min_end > 59:
            min_end = -1
    else:
        min_end = -1

    return (hr_ini, min_ini, hr_end, min_end)


class EventType(IntEnum):
    Year = auto()
    Month = auto()
    Week = auto()
    Day = auto()
    YearRecurring = auto()
    MonthRecurring = auto()
    WeekRecurring = auto()

@dataclass
class CalendarEvent:
    id: str
    event_type: EventType
    date: str
    hour_range: tuple[int, int, int, int]
    tags: list[str]
    context: str
    event: str
    custom: dict[str, str]
    finished: bool

    def __post_init__(self):
        if not self.id:
            self.id = suid()

    def serialize(self) -> str:
            txt = []
            txt.append(self.date + " ")
            hr_range = ""
            if self.hour_range[0] >= 0 and self.hour_range[1] >= 0:
                hr_range = str(self.hour_range[0]) + ":" + str(self.hour_range[1])
            elif self.hour_range[0] >= 0:
                hr_range = str(self.hour_range[0])
            if self.hour_range[2] >= 0 and self.hour_range[3] >= 0:
                hr_range += "-" + str(self.hour_range[2]) + ":" + str(self.hour_range[3])
            elif self.hour_range[2] >= 0:
                hr_range += "-" + str(self.hour_range[2])

            if len(hr_range) > 0:
                txt.append(hr_range)

            txt.append(self.event.strip())

            for t in self.tags:
                txt.append("+" + t)
            if self.context:
                txt.append("@" + self.context)
    
            for k, v in self.custom.items():
                txt.append("{}:{}".format(k, v))
            if self.id:
                txt.append("id:" + self.id)
            txt.append("\n")
            return " ".join(txt)

    def display(self, config) -> str:
        txt = []
        cls = config['calendar.colors']['clear']

        txt.append(self.date + " ")

        hr_range = ""
        if self.hour_range[0] >= 0 and self.hour_range[1] >= 0:
            hr_range = str(self.hour_range[0]) + ":" + str(self.hour_range[1])
        elif self.hour_range[0] >= 0:
            hr_range = str(self.hour_range[0])

        if self.hour_range[2] >= 0 and self.hour_range[3] >= 0:
            hr_range += "-" + str(self.hour_range[2]) + ":" + str(self.hour_range[3])
        elif self.hour_range[2] >= 0:
            hr_range += "-" + str(self.hour_range[2])

        if len(hr_range) > 0:
            txt.append(hr_range)

        txt.append(self.event)
        
        for t in self.tags:
            c = config['calendar.colors']['tags']
            c2 = cls
            txt.append(c+"+" + t + c2)

        if self.context:
            c = config['calendar.colors']['context']
            c2 = cls
            txt.append(c+"@" + self.context+c2)

        for k, v in self.custom.items():
            c = ""
            c2 = ""
            if not self.finished:
                c = config['calendar.colors'].get('custom_'+k)
                if not c:
                    c = config['calendar.colors']['custom']
                c2 = cls
            txt.append(c+"{}:{} ".format(k, v)+c2)

        if self.id:
            c = ""
            c2 = ""
            if not self.finished:
                c = config['calendar.colors']['id']
                c2 = cls
            txt.append(c+"id:" + self.id+c2)

        return " ".join(txt)+cls
    
    @classmethod
    def parse(cls, text: str) -> 'CalendarEvent|None':
        id = ""
        event_type = EventType.Year        
        date = ""
        hour_ini = -1
        min_ini = -1
        hour_end = -1
        min_end = -1
        tags = []
        custom = {}
        context = ""
        event = []
        finished = False

        parts = text.split("  ")
        date_part = ""
        events_part = ""
        if len(parts) > 1:
            date_part = parts[0]
            events_part = parts[1]
        else:
            date_part = text

        dt_res = date_regexp.match(date_part)
        if dt_res:
            if dt_res.group('week') and not dt_res.group('weekday'):
                event_type = EventType.Week
                date = "{}-{}-{}".format(dt_res.group('year'), dt_res.group('month'), dt_res.group('day'))
            elif dt_res.group('day'):
                event_type = EventType.Day
                date = "{}-{}-{}".format(dt_res.group('year'), dt_res.group('month'), dt_res.group('day'))
            elif dt_res.group('month'):
                event_type = EventType.Month
                date = "{}-{}-01".format(dt_res.group('year'), dt_res.group('month'))
            elif dt_res.group('year'):
                event_type = EventType.Year
                date = "{}-01-01".format(dt_res.group('year'), dt_res.group('month'))
            else:
                event_type = None

        if event_type:
            for i, ep in enumerate(events_part.split(" ")):
                ep = ep.strip()
                if i == 0 and hour_regexp.match(ep):
                    hour_ini, min_ini, hour_end, min_end = parse_hour_range(ep)
                elif tag_regexp.match(ep):
                    tags.append(ep[1:])
                elif context_regexp.match(ep):
                    context = ep[1:]
                elif custom_regexp.match(ep):
                    custom_str = ep.split(":")
                    if custom_str[0] == 'id':
                        id = custom_str[1]
                    else:
                        custom[custom_str[0]] = custom_str[1]
                else:
                    event.append(ep)

            event = CalendarEvent(id, event_type, date, (hour_ini, min_ini, hour_end, min_end), tags, context, " ".join(event), custom, finished)
            return event
        
        return None

class Calendar:
    def __init__(self, config):
        self.config = config
        self.events: list[CalendarEvent] = []

    def add(self, reg: CalendarEvent):
        self.events.append(reg)

    def sort(self):
        self.events.sort(key=lambda ev: (ev.date, ev.hour_range))

    def save(self, config):
        files = self.file_names(config)
        cal_file = files[0]

        dir = os.path.dirname(cal_file)
        if not os.path.isdir(dir):
            os.makedirs(dir)
        
        with open(cal_file, 'w') as f:
            for t in self.events:
                f.write(t.serialize())

    def delete(self, args):
        for arg_id in args.ids:
            found = False
            arg_id = arg_id.replace('id:', '', 1)
            for ev in self.events:
                if arg_id == ev.id:
                    self.events.remove(ev)
                    found = True
                    print("{} deleted".format(arg_id))
                    break
            if not found:
                print("{} not found".format(arg_id))

    def list_events(self, args) -> list[str]:
            flist = []
            rlist = self.events
            # creation date start
            # if args.cds:
            #     rlist = filter(lambda r: r.created_date >= args.cds, rlist)
            # # creation date end
            # if args.cde:
            #     rlist = filter(lambda r: r.created_date <= args.cde, rlist)
            
            # # finished only
            # if args.fo:
            #     rlist = filter(lambda r: r.finished, rlist)
            # # only finished (default)
            # elif not args.f:
            #     rlist = filter(lambda r: not r.finished, rlist)
            
            for ev in rlist:
                flist.append(ev.display(self.config))

            return flist

    @classmethod
    def file_names(cls, config) -> list[str]:
        root = pathlib.Path(config['shared']['root'])
        file = os.path.join(root, config['calendar']['root'], config['calendar']['filename'])
        file = dates.parse(file)
        return [os.path.expanduser(file)]
        
    @classmethod
    def open(cls, config) -> 'Calendar':
        files = cls.file_names(config)
        cal_file = files[0]

        cal = cls(config)
        if os.path.isfile(cal_file):
            with open(cal_file, 'r') as f:
                for line in f.readlines():
                    reg = CalendarEvent.parse(line)
                    if reg:
                        cal.add(reg)
        return cal

    
    