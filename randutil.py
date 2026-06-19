#!/usr/bin/env python3
"""
randutil - Random Utilities Toolkit
A lightweight CLI tool for generating random numbers, passwords, dice rolls,
picking items, colors, dates, UUIDs, and inspirational quotes.

No external dependencies - pure Python standard library.
Perfect for quick decisions, testing, security, or just fun.

Usage examples:
  python randutil.py number 1 100
  python randutil.py password 20 --special
  python randutil.py dice 20 3
  python randutil.py pick "TIG welding" "Stick welding" "MIG welding" "Flux core"
  python randutil.py surprise

Built with ❤️ using connectors and deployed via GitHub.
"""

import argparse
import datetime
import random
import secrets
import string
import sys
import uuid


QUOTES = [
    "The best way out is always through. — Robert Frost",
    "Every accomplishment starts with the decision to try. — John F. Kennedy",
    "Welding is not just a skill — it's the art of joining strength with precision.",
    "Discipline is the bridge between goals and accomplishment. — Jim Rohn",
    "A smooth sea never made a skilled sailor. — Franklin D. Roosevelt",
    "The only limit to our realization of tomorrow is our doubts of today. — Franklin D. Roosevelt",
    "Success is not final, failure is not fatal: it is the courage to continue that counts. — Winston Churchill",
    "In the middle of difficulty lies opportunity. — Albert Einstein",
    "Measure twice, cut once — and weld with purpose.",
    "Your only limit is the one you set yourself. Keep showing up.",
    "The future belongs to those who believe in the beauty of their dreams. — Eleanor Roosevelt",
    "Small sparks create the strongest bonds — in welding and in life.",
    "Do what you can, with what you have, where you are. — Theodore Roosevelt",
    "Persistence beats resistance every time.",
    "Build something today that your future self will thank you for.",
]


def generate_password(length: int = 16, upper: bool = True, digits: bool = True, special: bool = True) -> str:
    """Generate a cryptographically secure random password."""
    if length < 4:
        length = 4
    alphabet = string.ascii_lowercase
    if upper:
        alphabet += string.ascii_uppercase
    if digits:
        alphabet += string.digits
    if special:
        alphabet += string.punctuation
    # Ensure at least one of each required type
    password = []
    if upper:
        password.append(secrets.choice(string.ascii_uppercase))
    if digits:
        password.append(secrets.choice(string.digits))
    if special:
        password.append(secrets.choice(string.punctuation))
    # Fill the rest
    remaining = length - len(password)
    password.extend(secrets.choice(alphabet) for _ in range(remaining))
    # Shuffle for randomness
    secrets.SystemRandom().shuffle(password)
    return ''.join(password)


def random_number(min_val: int = 1, max_val: int = 100) -> int:
    """Return a random integer between min_val and max_val (inclusive)."""
    if min_val > max_val:
        min_val, max_val = max_val, min_val
    return random.randint(min_val, max_val)


def random_float(min_val: float = 0.0, max_val: float = 1.0, decimals: int = 2) -> float:
    """Return a random float rounded to decimals places."""
    if min_val > max_val:
        min_val, max_val = max_val, min_val
    value = random.uniform(min_val, max_val)
    return round(value, decimals)


def coin_flip() -> str:
    """Flip a coin and return Heads or Tails with flair."""
    result = random.choice(["HEADS", "TAILS"])
    emoji = "🪙" if result == "HEADS" else "🪙"
    return f"{emoji}  {result}!"


def roll_dice(sides: int = 6, rolls: int = 1) -> list:
    """Roll one or more dice with the given number of sides."""
    if sides < 2:
        sides = 6
    if rolls < 1:
        rolls = 1
    return [random.randint(1, sides) for _ in range(rolls)]


def pick_random(items: list) -> str:
    """Pick one random item from the provided list."""
    if not items:
        return "No items provided to pick from!"
    return random.choice(items)


def shuffle_list(items: list) -> list:
    """Return a shuffled copy of the list."""
    if not items:
        return []
    shuffled = items.copy()
    random.shuffle(shuffled)
    return shuffled


def random_color() -> dict:
    """Generate a random hex color and approximate RGB."""
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    hex_color = f"#{r:02X}{g:02X}{b:02X}"
    return {"hex": hex_color, "rgb": f"rgb({r}, {g}, {b})"}


def random_uuid() -> str:
    """Generate a random UUID v4."""
    return str(uuid.uuid4())


def random_date(start: str = None, end: str = None) -> str:
    """Generate a random date between start and end (YYYY-MM-DD). Defaults to past year."""
    if start is None:
        start_dt = datetime.date.today() - datetime.timedelta(days=365)
    else:
        start_dt = datetime.datetime.strptime(start, "%Y-%m-%d").date()
    if end is None:
        end_dt = datetime.date.today()
    else:
        end_dt = datetime.datetime.strptime(end, "%Y-%m-%d").date()

    if start_dt > end_dt:
        start_dt, end_dt = end_dt, start_dt

    delta = end_dt - start_dt
    random_days = random.randint(0, delta.days)
    result = start_dt + datetime.timedelta(days=random_days)
    return result.isoformat()


def get_random_quote() -> str:
    """Return a random inspirational quote."""
    return random.choice(QUOTES)


def surprise() -> str:
    """Run a random utility with sensible defaults and return nice output."""
    options = [
        ("number", lambda: f"🎲 Random number: {random_number(1, 100)}"),
        ("float", lambda: f"🔢 Random float: {random_float(0, 100, 2)}"),
        ("coin", lambda: coin_flip()),
        ("dice", lambda: f"🎲 Dice roll: {roll_dice(6, 2)}"),
        ("password", lambda: f"🔐 Strong password: {generate_password(16, True, True, True)}"),
        ("color", lambda: f"🎨 Random color: {random_color()['hex']} ({random_color()['rgb']})"),
        ("uuid", lambda: f"🗿 UUID: {random_uuid()}"),
        ("quote", lambda: f"💬 \"{get_random_quote()}\""),
    ]
    name, func = random.choice(options)
    return f"✨ Surprise! Running '{name}':
{func()}"


def main():
    parser = argparse.ArgumentParser(
        prog="randutil",
        description="Random Utilities Toolkit - Quick random generation for decisions, security, testing, and fun.",
        epilog="Examples: randutil number 10 50 | randutil password 24 --special | randutil surprise"
    )
    parser.add_argument("--version", action="version", version="randutil 1.0.0")

    subparsers = parser.add_subparsers(dest="command", help="Available utilities")

    # number
    p_num = subparsers.add_parser("number", help="Generate a random integer")
    p_num.add_argument("min", type=int, nargs="?", default=1, help="Minimum value (default: 1)")
    p_num.add_argument("max", type=int, nargs="?", default=100, help="Maximum value (default: 100)")

    # float
    p_float = subparsers.add_parser("float", help="Generate a random float")
    p_float.add_argument("min", type=float, nargs="?", default=0.0, help="Minimum value")
    p_float.add_argument("max", type=float, nargs="?", default=1.0, help="Maximum value")
    p_float.add_argument("--decimals", "-d", type=int, default=2, help="Decimal places (default: 2)")

    # coin
    subparsers.add_parser("coin", help="Flip a coin (Heads or Tails)")

    # dice
    p_dice = subparsers.add_parser("dice", help="Roll dice")
    p_dice.add_argument("sides", type=int, nargs="?", default=6, help="Number of sides (default: 6)")
    p_dice.add_argument("rolls", type=int, nargs="?", default=1, help="Number of rolls (default: 1)")

    # password
    p_pass = subparsers.add_parser("password", help="Generate a secure random password")
    p_pass.add_argument("length", type=int, nargs="?", default=16, help="Password length (default: 16, min 4)")
    p_pass.add_argument("--no-upper", action="store_true", help="Exclude uppercase letters")
    p_pass.add_argument("--no-digits", action="store_true", help="Exclude digits")
    p_pass.add_argument("--no-special", action="store_true", help="Exclude special characters")

    # pick
    p_pick = subparsers.add_parser("pick", help="Pick one random item from a list")
    p_pick.add_argument("items", nargs="+", help="Items to choose from (space or comma separated)")

    # shuffle
    p_shuffle = subparsers.add_parser("shuffle", help="Shuffle a list of items")
    p_shuffle.add_argument("items", nargs="+", help="Items to shuffle")

    # color
    subparsers.add_parser("color", help="Generate a random hex color code")

    # uuid
    subparsers.add_parser("uuid", help="Generate a random UUID v4")

    # date
    p_date = subparsers.add_parser("date", help="Pick a random date in a range")
    p_date.add_argument("--start", "-s", type=str, default=None, help="Start date YYYY-MM-DD (default: 1 year ago)")
    p_date.add_argument("--end", "-e", type=str, default=None, help="End date YYYY-MM-DD (default: today)")

    # quote
    subparsers.add_parser("quote", help="Get a random inspirational quote")

    # surprise
    subparsers.add_parser("surprise", help="Run a completely random utility (fun mode!)")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(0)

    try:
        if args.command == "number":
            print(f"🎲 Random number ({args.min}–{args.max}): {random_number(args.min, args.max)}")

        elif args.command == "float":
            val = random_float(args.min, args.max, args.decimals)
            print(f"🔢 Random float ({args.min}–{args.max}): {val}")

        elif args.command == "coin":
            print(coin_flip())

        elif args.command == "dice":
            rolls = roll_dice(args.sides, args.rolls)
            total = sum(rolls) if len(rolls) > 1 else rolls[0]
            print(f"🎲 Rolled {args.rolls} × d{args.sides}: {rolls}  → Total: {total}")

        elif args.command == "password":
            pwd = generate_password(
                length=args.length,
                upper=not args.no_upper,
                digits=not args.no_digits,
                special=not args.no_special
            )
            print(f"🔐 Generated password ({args.length} chars):\n{pwd}")

        elif args.command == "pick":
            # Support comma or space separated
            items = []
            for item in args.items:
                if "," in item:
                    items.extend([x.strip() for x in item.split(",") if x.strip()])
                else:
                    items.append(item)
            chosen = pick_random(items)
            print(f"🎯 Picked: {chosen}")

        elif args.command == "shuffle":
            items = []
            for item in args.items:
                if "," in item:
                    items.extend([x.strip() for x in item.split(",") if x.strip()])
                else:
                    items.append(item)
            shuffled = shuffle_list(items)
            print("🔀 Shuffled list:")
            for i, item in enumerate(shuffled, 1):
                print(f"  {i}. {item}")

        elif args.command == "color":
            c = random_color()
            print(f"🎨 Random color: {c['hex']}")
            print(f"   RGB: {c['rgb']}")

        elif args.command == "uuid":
            print(f"🗿 Random UUID v4:\n{random_uuid()}")

        elif args.command == "date":
            d = random_date(args.start, args.end)
            print(f"🇰 Random date: {d}")

        elif args.command == "quote":
            print(f"💬 {get_random_quote()}")

        elif args.command == "surprise":
            print(surprise())

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
