# Phone battery verdict entry: one deadpan line, twenty words.
# The pigeon in 4K is the specific everyday detail that does the work.
import os

TEXT = (
    "Three percent. You skipped the charger at lunch, filmed a pigeon "
    "in 4K, and now I'm somehow your train ticket."
)


def main():
    # Guard the gate: one line, at most 25 words, at most 200 characters.
    assert "\n" not in TEXT
    assert len(TEXT.split()) <= 25
    assert 1 <= len(TEXT) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
