"""One line of advice for someone starting over.

Craft choices:
- "One tiny promise" turns a vague fresh start into a single, concrete
  action small enough to actually do today, which makes it actionable
  rather than merely encouraging.
- Repeating it "again tomorrow" quietly rejects the all-at-once reboot:
  a fresh start is framed as two kept days, not a dramatic reinvention.
- Ending on watching trust grow "back" names the real wound of starting
  over (lost faith in yourself) and offers repair you can observe in
  your own kept promises, not hype you have to talk yourself into.
- Plain words throughout, one sentence, no jargon and no second clause
  competing for attention.
"""

from pathlib import Path

LINE = (
    "Begin with one tiny promise you can keep today, keep it again "
    "tomorrow, and watch trust in yourself grow back."
)


def main() -> None:
    print(LINE)
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
