ENTRY = "Five minutes before the deadline, our shared doc said Anonymous Otter was editing, fixing the deck while everyone with a name and a salary watched. We promoted the otter."


def main():
    assert 1 <= len(ENTRY) <= 280
    assert ENTRY.strip()
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
