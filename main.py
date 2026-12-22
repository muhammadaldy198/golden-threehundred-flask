# SPDX-License-Identifier: MIT
import os

# Golden Three-Hundred Decigram: 300g, 54.0g fragrance + 246g alcohol.
# Vanilla heaviest 9.0g, bergamot smallest 0.6g. Checkpoints 21.0/44.0/54.0.
RECIPE = (
    "Golden Three-Hundred Decigram, a J'adore-inspired perfume "
    "for one 300g bottle, cosmetic-grade oils only, never food "
    "extracts. Weigh on a 0.1g scale into 246g perfumer's "
    "alcohol, base first: vanilla 9.0g, musk 6.0g, cedar 3.6g, "
    "blackberry 2.4g; scale checkpoint 21.0g, reweigh if it "
    "misses. Heart next: jasmine 6.5g, rose 5.4g, "
    "lily-of-the-valley 3.1g, tuberose 2.2g, freesia 1.8g, plum "
    "1.7g, orchid 1.3g, violet 1.0g; checkpoint 44.0g. Top last: "
    "pear 2.9g, magnolia 2.0g, melon 1.9g, peach 1.8g, mandarin "
    "0.8g, bergamot 0.6g, smallest because it shouts; checkpoint "
    "54.0g fragrance. If any supplier IFRA limit is lower, cut "
    "that note to the limit and top up with alcohol. Cap, shake "
    "daily the first week, cure cool and dark 28 days; paper-test "
    "day 7 and 21, pear first, jasmine-rose heart, vanilla-musk "
    "trail. Patch test one spray on your inner forearm, wait 24 "
    "hours, wash off if it itches."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
