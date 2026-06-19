# randutil - Random Utilities Toolkit

A fun, lightweight, zero-dependency Python CLI for generating random values — numbers, secure passwords, dice rolls, colors, dates, UUIDs, shuffled lists, and inspirational quotes.

Perfect for:
- Quick decision making ("Should I TIG or MIG today?")
- Generating strong passwords
- Testing and simulations
- Learning (random welding-themed quotes included!)
- Just having fun in the terminal

**No pip installs needed.** Pure Python 3 stdlib.

## Quick Start

```bash
# Run directly
python randutil.py --help

# Make it executable (recommended)
chmod +x randutil.py
./randutil.py number 5 25

# Or copy/rename for global use (optional)
cp randutil.py ~/.local/bin/randutil
```

## Available Commands

| Command     | Description                              | Example |
|-------------|------------------------------------------|---------|
| `number`    | Random integer in range                  | `randutil number 10 500` |
| `float`     | Random float with decimals               | `randutil float 0 100 --decimals 3` |
| `coin`      | Flip a coin (Heads/Tails)                | `randutil coin` |
| `dice`      | Roll one or more dice                    | `randutil dice 20 3` |
| `password`  | Cryptographically secure password        | `randutil password 24 --special` |
| `pick`      | Pick one random item from list           | `randutil pick TIG MIG Stick "Flux Core"` |
| `shuffle`   | Shuffle and print a list                 | `randutil shuffle apple banana cherry date` |
| `color`     | Random hex + RGB color                   | `randutil color` |
| `uuid`      | Generate UUID v4                         | `randutil uuid` |
| `date`      | Random date in optional range            | `randutil date --start 2025-01-01 --end 2025-06-30` |
| `quote`     | Random inspirational / welding-themed quote | `randutil quote` |
| `surprise`  | Run a completely random utility!         | `randutil surprise` |

### Password Options
- `--no-upper`   → no uppercase
- `--no-digits`  → no numbers
- `--no-special` → no punctuation

## Examples

```bash
# Strong 20-char password with everything
randutil password 20

# Pick a random welding process
randutil pick TIG "Stick (SMAW)" MIG "Flux-Cored"

# Roll 4d6 (like D&D stats)
randutil dice 6 4

# Random future date for planning
randutil date --start 2026-07-01 --end 2026-12-31

# Surprise me!
randutil surprise
```

## Themed Quotes
Includes a curated list of motivational quotes with a light welding / veteran / trades twist — because building things (and yourself) takes sparks of inspiration.

## How This Was Built
This tool was created by Grok (xAI) using the user's connected services:
- **GitHub** (via connectors) to create the repository and push the code
- Designed to be simple, useful, and extensible
- Future ideas: add more utilities, make it a pip package, add web UI, integrate with Google Calendar for "random reminder" etc.

## Contributing
Pull requests welcome! Ideas for new utilities:
- Random military time / phonetic alphabet
- Random welder WPS parameter generator (educational)
- Random farm equipment maintenance tip
- Integration with connected tools (e.g. add random event to Google Calendar)

## License
MIT — do whatever you want with it. Have fun randomizing responsibly!

---

Made with precision and a spark of creativity • Corpus Christi / Tulsa vibes • 2026

Repository: https://github.com/g3tmoney1/random-utilities-tool
