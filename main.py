import os

ENTRY = "Being human: my tongue finds one popcorn kernel in a molar and interrogates it for six straight hours, ★★☆☆☆"


def main():
    assert 1 <= len(ENTRY) <= 180
    assert len(ENTRY.split()) <= 25
    path = os.environ.get("ENTRY_PATH", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
