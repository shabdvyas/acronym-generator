# Acronym Generator

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![CLI](https://img.shields.io/badge/Type-CLI-orange)

Turn any phrase into an acronym — and expand well-known acronyms back into their full forms.

## Features

- Generates acronyms from any phrase (stopwords skipped by default)
- `--include-stopwords` keeps words like "and" and "of"
- `--expand` looks up 15 built-in acronyms (NASA, AI, HTML, API, and more)
- `--list` shows every known acronym and its expansion

## How to Run

```bash
python acronym_generator.py "National Aeronautics and Space Administration"
python acronym_generator.py --expand NASA
python acronym_generator.py --list
```

## Example Output

```
NASA
NASA = National Aeronautics and Space Administration
```

## Author

**Shabd Vyas** — Junior AI Engineer
