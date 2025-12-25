from pathlib import Path


def read_file(filename):
    if not Path(filename).exists():
        return None

    with open(filename, 'r') as file:
        return file.read()
