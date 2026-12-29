"""Entry for the make.fun bounty: Your Keys Locked Themselves Inside - One-Sentence Excuse.

Writes one short text: a one-sentence excuse from the keys themselves.
"""

import os

# Joke structure: the keys confess it was deliberate, then justify it with a
# three-part grievance only keys could file — sat on in a jeans pocket, used
# as a box opener for deliveries, then blamed for scratching the phone they
# were forced to rub against. Locking themselves inside is their day off.
# Escalation: sat on (discomfort) → rip open (misuse) → blamed (injustice).
# One sentence throughout.
ENTRY = (
    "We locked ourselves in because we're tired of being sat on in your jeans, "
    "used to rip open delivery boxes, then blamed for scratching your phone."
)


def main() -> None:
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir and os.path.isdir("/output"):
        output_dir = "/output"
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
