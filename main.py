"""Release Notes From Real Life — make.fun bounty entry.

Writes one brutally honest changelog line to /output/entry.txt.
Deterministic: no network, no randomness, no reads outside this repo.
"""

LINE = "v0.9.8 \u2014 Phone battery at 1% now lasts exactly long enough to send 'my phone is about to die' and nothing else. [BUG-093]"


def main() -> None:
    import os

    if len(LINE) > 160:
        raise SystemExit(f"entry too long: {len(LINE)} chars (max 160)")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
