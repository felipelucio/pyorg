import datetime

def year() -> str:
    return datetime.datetime.now().strftime("%Y")

def month() -> str:
    return datetime.datetime.now().strftime("%m")

def day() -> str:
    return datetime.datetime.now().strftime("%d")

def hour() -> str:
    return datetime.datetime.now().strftime("%H")

def minutes() -> str:
    return datetime.datetime.now().strftime("%M")

def seconds() -> str:
    return datetime.datetime.now().strftime("%S")

def iso_year() -> str:
    return datetime.date.today().isoformat()

def parse(text: str) -> str:
    return text.format_map({
        'year': year(),
        'month': month(),
        'day': day(),
        'hour': hour(),
        'minutes': minutes(),
        'seconds': seconds(),
        'iso_year': iso_year(),
    })