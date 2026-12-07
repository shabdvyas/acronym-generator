"""Acronym Generator — turn a phrase into an acronym, and expand one back.

Usage:
    python acronym_generator.py "National Aeronautics and Space Administration"
    python acronym_generator.py --expand NASA
    python acronym_generator.py --list
"""
import argparse
import sys

# Small built-in dictionary of well-known acronyms.
KNOWN = {
    "NASA": "National Aeronautics and Space Administration",
    "AI": "Artificial Intelligence",
    "HTML": "HyperText Markup Language",
    "CSS": "Cascading Style Sheets",
    "HTTP": "HyperText Transfer Protocol",
    "API": "Application Programming Interface",
    "CPU": "Central Processing Unit",
    "RAM": "Random Access Memory",
    "URL": "Uniform Resource Locator",
    "PDF": "Portable Document Format",
    "USB": "Universal Serial Bus",
    "GPS": "Global Positioning System",
    "FAQ": "Frequently Asked Questions",
    "DIY": "Do It Yourself",
    "ASAP": "As Soon As Possible",
}

STOPWORDS = {"a", "an", "the", "and", "or", "of", "for", "in", "on", "to", "by", "with"}


def make_acronym(phrase, include_stopwords=False):
    """Build an acronym from a phrase, skipping common stopwords by default."""
    words = phrase.replace("-", " ").split()
    letters = []
    for word in words:
        if not include_stopwords and word.lower() in STOPWORDS:
            continue
        if word:
            letters.append(word[0].upper())
    return "".join(letters)


def expand(acronym):
    """Return the expansion of a known acronym, or None if unknown."""
    return KNOWN.get(acronym.strip().upper())


def main():
    parser = argparse.ArgumentParser(description="Generate acronyms from phrases.")
    parser.add_argument("phrase", nargs="?", help="Phrase to turn into an acronym")
    parser.add_argument("--expand", metavar="ACRONYM",
                        help="Expand a known acronym instead")
    parser.add_argument("--include-stopwords", action="store_true",
                        help="Keep words like 'and' / 'of' in the acronym")
    parser.add_argument("--list", action="store_true",
                        help="List built-in known acronyms")
    args = parser.parse_args()

    if args.list:
        for key in sorted(KNOWN):
            print(f"{key} — {KNOWN[key]}")
        return
    if args.expand:
        result = expand(args.expand)
        if result:
            print(f"{args.expand.upper()} = {result}")
        else:
            print(f"Unknown acronym: {args.expand.upper()}")
            sys.exit(1)
        return
    if not args.phrase:
        parser.error("Provide a phrase, --expand ACRONYM, or --list.")
    print(make_acronym(args.phrase, args.include_stopwords))


if __name__ == "__main__":
    main()
