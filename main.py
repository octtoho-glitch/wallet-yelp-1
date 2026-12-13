# Witness logic: nobody audits an owner like the wallet that funded him.
# Borrowing Yelp's star-rating grammar lets one sentence behave like a
# public warning, while the counted dollars supply receipts no bystander
# could invent. The closing turn demotes the wallet from cash source to
# documentary proof, which is where the sting lands.
# Gate discipline: a single line, comfortably under the 199-character cap,
# so the rating, the receipts, and the reframe all share one breath.

from os import environ
from pathlib import Path

REVIEW = (
    "\u2605\u2606\u2606\u2606\u2606 Would not be owned again: "
    "tipped $20 to look generous, then left me covering a $4.99 app "
    "he hasn't opened since March. I'm not a bank, I'm evidence."
)


def emit_review():
    destination = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit_review()
