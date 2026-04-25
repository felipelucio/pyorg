import os, pathlib
from dataclasses import dataclass
from enum import IntEnum, auto
from datetime import datetime
from shared import dates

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
    type: EventType
    date: str
    tags: list[str]
    context: str
    event: str
    finished: bool
    
    @classmethod
    def parse(cls, text: str) -> 'CalendarEvent':
        id = ""
        type = EventType.Year
        date = dates.iso_year()
        tags = []
        context = ""
        event = ""
        finished = False

        parts = text.split("  ")
        if len(parts) > 1:
            date_part = parts[0]
            events_part = parts[1]
        else:
            date_part = text

        event = CalendarEvent(id, type, date, tags, context, event, finished)
        return event

class Calendar:
    def __init__(self, config):
        self.config = config
        self.events: list[CalendarEvent] = []

    def add(self, reg: CalendarEvent):
        self.events.append(reg)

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