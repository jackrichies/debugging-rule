#!/usr/bin/env python3
"""Write one debugging rule to /output/entry.txt.

The rule names one real trap (a silent success: a step that reports
success while nothing actually changed) and hands over one concrete
move (verify the side effect directly before continuing).
"""

RULE = "If a command exits zero but nothing changed, treat it as failed and verify the side effect yourself before continuing."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RULE)
    print(f"Wrote {len(RULE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
