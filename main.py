import os

ENTRY_PARTS = [
    "My shoelace snapped, ",
    "I tied the ends together, ",
    "and spent 12 minutes walking ",
    "like both shoes were ",
    "in a custody arrangement.",
]


def build_entry():
    return "".join(ENTRY_PARTS)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(text):
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")


def main():
    entry = build_entry()
    write_entry(entry)
    print(entry)


if __name__ == "__main__":
    main()

