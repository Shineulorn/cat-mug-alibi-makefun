"""Cat mug alibi — one-line entry."""

# The sunbeam was clearly reserved for the cat.
ENTRY = "That mug had the audacity to invade the cat’s designated sunbeam on the counter."


def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert len(ENTRY) <= 160, "entry must stay within 160 characters"
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
