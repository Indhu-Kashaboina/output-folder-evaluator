import os

def list_files(directory="."):
    files = []

    for file in os.listdir(directory):
        path = os.path.join(directory, file)

        if os.path.isfile(path):
            files.append(file)

    return files


def read_file(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()