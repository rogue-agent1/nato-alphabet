#!/usr/bin/env python3
"""NATO Alphabet - Convert text to/from NATO phonetic alphabet."""
import sys

NATO = {"A":"Alpha","B":"Bravo","C":"Charlie","D":"Delta","E":"Echo","F":"Foxtrot",
    "G":"Golf","H":"Hotel","I":"India","J":"Juliet","K":"Kilo","L":"Lima","M":"Mike",
    "N":"November","O":"Oscar","P":"Papa","Q":"Quebec","R":"Romeo","S":"Sierra",
    "T":"Tango","U":"Uniform","V":"Victor","W":"Whiskey","X":"X-ray","Y":"Yankee",
    "Z":"Zulu","0":"Zero","1":"One","2":"Two","3":"Three","4":"Four","5":"Five",
    "6":"Six","7":"Seven","8":"Eight","9":"Niner"}

REVERSE = {v.upper(): k for k, v in NATO.items()}

def encode(text):
    words = []
    for c in text.upper():
        if c in NATO: words.append(NATO[c])
        elif c == " ": words.append("[space]")
        else: words.append(c)
    return words

def decode(words):
    return "".join(REVERSE.get(w.upper(), w[0] if w.startswith("[") else w) for w in words)

def main():
    text = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else "Hello World"
    words = encode(text)
    print(f"=== NATO Phonetic Alphabet ===\n")
    print(f"Text: {text}")
    print(f"NATO: {' · '.join(words)}")
    print(f"\nSpelling:")
    for c, w in zip(text.upper(), words):
        if c != " ": print(f"  {c} — {w}")

if __name__ == "__main__":
    main()
