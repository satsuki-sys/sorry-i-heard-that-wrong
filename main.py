#!/usr/bin/env python3
"""Writes the funniest one-line apology a smart speaker gives after
mishearing its owner, to /output/entry.txt."""

ENTRY = "Sorry \u2014 I heard 'call Mom' and called a mom. She's on her way, and she already sounds disappointed in you."

def main():
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
