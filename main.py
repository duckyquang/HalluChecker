import sys


def read_tex(path):
    # Reads a .tex file and returns its content as a string.
    with open(path, encoding="utf-8") as f:
        return f.read()


print(read_tex(sys.argv[1]))
