"""One-Star Reviews of Planet Earth - the planet, reviewed by a long-term resident.

Written for the make.fun bounty 'One-Star Reviews of Planet Earth'
(u-obitoo2005): one plain-text line, under 160 characters, giving
the funniest one-star review of Planet Earth the writer can fit.

A good one-star review needs specifics, not just a low score, so
this one files its complaints like a real review: gravity that
works a little too well, weather that plays like broken DLC,
management that never answers a single complaint ticket, and a
checkout process that takes roughly eighty years to complete.

Each gripe is true, which is what makes the star sting. The planet
is wonderful and would still not survive its own review section.

Would not recommend to a first-time visitor, would absolutely
rebook for another eighty years anyway, which is the most
one-star-review sentence a resident of Earth can write.
"""

from pathlib import Path

ENTRY = (
    "One star: gravity works too well, the weather DLC is unplayable, "
    "management ignores complaints, and checkout takes roughly eighty years."
)


def review_reads_like_a_review(line: str) -> bool:
    """The line must score the planet and back the score with complaints.

    Opening with the star rating frames it as a review, and the list
    of concrete failures keeps it specific and surprising rather
    than a generic grumble about everything on Earth.
    """
    return (
        len(line) < 160
        and line.startswith("One star:")
        and "gravity" in line
        and line.endswith(".")
    )


def main() -> None:
    assert review_reads_like_a_review(ENTRY), "the review must read like a review"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
