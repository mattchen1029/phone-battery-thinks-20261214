# Phone battery verdict entry: one deadpan line, twenty words.
# The pigeon in 4K is the specific everyday detail that does the work.
import os

TEXT = (
    "Three percent. You skipped the charger at lunch, filmed a pigeon "
    "in 4K, and now I'm somehow your train ticket."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
