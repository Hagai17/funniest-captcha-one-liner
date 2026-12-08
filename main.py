"""Funniest CAPTCHA One-Liner entry.

Candidates drafted and duelled pairwise (both orders) against the judge
criteria: CAPTCHA speaking to the human, first-read twist/sting, polite +
suspicious + faintly smug machine voice, tight, fresh angle.

Shortlist included traffic-light suspicion, a self-ticking checkbox,
failing twice like everyone else, and being too calm to be human.
The behavioural-timing angle won: it is specific to how a CAPTCHA
actually judges people, and the sting lands on the human's competence.
"""

import os

# Revision after the local gate check: the first draft ("That took 0.4
# seconds... Please try again, worse.") was tight but thin on fake
# politeness. Adding the courteous "Thank you", the double suspicion of
# "too fast and too calm", and ending on misplaced confidence sharpened
# the smug machine voice without adding padding.
LINE = (
    "Thank you. That was too fast and too calm. Please retry like a "
    "human: squint, hesitate, and click the wrong bus with confidence."
)


def main() -> None:
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
