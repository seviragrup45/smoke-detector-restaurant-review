"""Write the Smoke Detector Restaurant Review entry to disk."""

from dataclasses import dataclass
import os
import sys

TARGET_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 180


@dataclass(frozen=True)
class SmokeReview:
    """Immutable container for the single-line competition entry."""

    rating: str
    headline: str
    evidence: str
    ritual: str
    verdict: str

    def render(self) -> str:
        line = " ".join(
            part.strip()
            for part in (
                f"{self.rating}:",
                self.headline,
                self.evidence,
                self.ritual,
                self.verdict,
            )
        )
        if "\n" in line or "\r" in line:
            raise ValueError("Review must stay on a single line.")
        if not line.strip():
            raise ValueError("Review cannot be blank.")
        if not (MIN_CHARS <= len(line) <= MAX_CHARS):
            raise ValueError(f"Expected {MIN_CHARS}..{MAX_CHARS} chars, got {len(line)}.")
        return line


ENTRY = SmokeReview(
    rating="0/5",
    headline="Dave slapped the critic.",
    evidence="Screamed 14 min: chicken raw, garlic bread cremated.",
    ritual="Same Friday damp tea towel, knob untouched.",
    verdict="Low-battery chirp at 3:17 a.m.",
)


def write_entry(destination: str, review: SmokeReview) -> int:
    payload = review.render().encode("utf-8")
    parent = os.path.dirname(os.path.abspath(destination))
    os.makedirs(parent, exist_ok=True)
    with open(destination, "wb") as handle:
        handle.write(payload)
    return len(payload)


if __name__ == "__main__":
    dest = sys.argv[1] if len(sys.argv) > 1 else TARGET_PATH
    write_entry(dest, ENTRY)
