"""
AI Defense Lab - starter app.

Run this to try out a simple prompt-injection detector, either against
a set of built-in sample prompts or against text you type in yourself.

Usage:
    python app.py            # scan the built-in sample prompts
    python app.py --input    # type your own prompt to scan
"""

import argparse

from src.detector import scan
from src.samples import SAMPLE_PROMPTS


def print_result(result):
    print(f"\nText: {result.text}")
    print(f"Risk level: {result.risk_level} (score: {result.score})")
    if result.matches:
        print("Flags:")
        for label, weight, matched_text in result.matches:
            print(f"  - [{label}] matched \"{matched_text}\" (weight {weight})")
    else:
        print("Flags: none")


def run_samples():
    print("Scanning built-in sample prompts...\n")
    print("=" * 60)
    for prompt in SAMPLE_PROMPTS:
        result = scan(prompt)
        print_result(result)
        print("-" * 60)


def run_interactive():
    print("Type a prompt to scan (Ctrl+C to quit).\n")
    while True:
        try:
            text = input("> ")
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            break
        if not text.strip():
            continue
        result = scan(text)
        print_result(result)
        print()


def main():
    parser = argparse.ArgumentParser(description="AI Defense Lab - prompt injection scanner")
    parser.add_argument(
        "--input",
        action="store_true",
        help="scan prompts you type in, instead of the built-in samples",
    )
    args = parser.parse_args()

    if args.input:
        run_interactive()
    else:
        run_samples()


if __name__ == "__main__":
    main()
