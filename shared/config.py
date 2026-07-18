import os
import configparser

DEFAULT_ROOT = '~/.organizer/'
DEFAULT_CONFIG = 'config.ini'

Config = configparser.ConfigParser()
Config['shared'] = {
    'root': DEFAULT_ROOT,
}

def load_config(path: str) -> None:
    global Config
    if os.path.isfile(path):
        with open(path, 'r') as f:
            Config.read_file(f)
    else:
        save_config(path)

def save_config(path: str) -> None:
    base = os.path.dirname(path)
    if not os.path.isdir(base):
        os.makedirs(base)
    with open(path, 'w') as f:
        Config.write(f)