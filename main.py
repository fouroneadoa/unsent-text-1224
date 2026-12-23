import os

SENTENCE = (
    "passed my driving test at 10:15, first try, and sat in the car park "
    "for ten minutes because you were the only person i wanted to tell "
    "and we're not us anymore"
)


def check_sentence(text):
    if not 1 <= len(text) <= 240:
        raise ValueError("entry must be 1 to 240 characters")
    if text.count(".") or text.count("!") or text.count("?"):
        raise ValueError("entry must be one sentence with no terminator inside")
    return text


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"


def main():
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(check_sentence(SENTENCE) + "\n")


if __name__ == "__main__":
    main()
