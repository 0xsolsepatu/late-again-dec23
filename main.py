import os

TEXT = (
    "Sorry I'm late: my alarm snoozed me, my keys hid, and my GPS "
    "took the scenic route through my own street."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
