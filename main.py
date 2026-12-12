import os

ENTRY_FILENAME = "entry.txt"

ENTRY = (
    "By the end of 2027, agents will ship better everyday apps: yours gets "
    "rebuilt nightly around your habits, while humans still ship one "
    "compromise for ten million strangers."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, ENTRY_FILENAME), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
