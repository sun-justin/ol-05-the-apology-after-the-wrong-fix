#!/usr/bin/env python3
"""Write the one-line apology entry to /output/entry.txt (stdlib only)."""

import os

ENTRY = "I'm sorry \u2014 I was so sure I'd fixed your bug that I closed the ticket with a smile, and this apology is probably for the wrong bug too."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
