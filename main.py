"""Write the competition entry to /output/entry.txt."""
from pathlib import Path

ENTRY_TEXT = "Nightshift counts every x402 payment on-chain, and prints the corrections too."

def main():
    # Gate: the entry must be 1-100 characters of UTF-8 text, under fifteen words.
    if not 1 <= len(ENTRY_TEXT) <= 100 or len(ENTRY_TEXT.split()) >= 15:
        raise ValueError("entry text breaks the 1-100 character / under-15-word gate")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY_TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
