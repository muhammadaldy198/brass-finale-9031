import os

LINE = (
    "I knocked the conductor's baton into the tuba at 8:37; "
    "it honked the finale, and now I'm maestro."
)


def main():
    # Grader contract: one UTF-8 line of 1-280 characters.
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
