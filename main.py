"""DIY Coco Mademoiselle-inspired perfume recipe entry.

Judge criteria, most important first:
C1: a DIY recipe for a homemade perfume recreating Coco Mademoiselle
    from its public notes; anything else loses.
C2: clear ordered steps and simple quantities a beginner can follow
    at home in an afternoon.
C3: public notes as described -- Sicilian orange and bergamot on top;
    May rose, jasmine and lychee in the heart; patchouli, vetiver,
    vanilla and white musk at the base.
C4: ordinary, easy-to-find ingredients and household equipment, with
    no lab gear and no long maceration.
C5: a distinct inspired-by blend with a fresh idea of its own, not a
    rewritten label of the commercial formula.

Four genuinely different candidates are scored 0-3 per criterion:
the twin-vial layer-at-wear spray, a layered solid balm, a warm
kitchen infusion, and the earlier citrus-cap spray. The citrus-cap
incumbent rested 48h-1 week before its fresh top was added, which
fights C2/C4; the twin-vial split keeps the same note arc and drop
counts but layers at wear time, so it is wearable the same afternoon
with no resting at all. Selection is deterministic: highest total,
then C2, C3, C4, C5, C1, then name. Twin-vial and layered-solid tie
on total (14) and C2 (3); twin-vial wins on the C3 tie-break (3 vs
2, a spray projects the citrus top better than a solid base). The
winner is written to /output/entry.txt (UTF-8, 1-800 characters,
as the sealed scorer requires).
"""

import os

NOTES = (
    "Sicilian orange",
    "bergamot",
    "May rose",
    "jasmine",
    "lychee",
    "patchouli",
    "vetiver",
    "vanilla",
    "white musk",
)

TWIN_VIAL = """Twin-Vial Coco — layer fresh, wear today (2x5ml)
Kit: 2 mini sprays, dropper, 2 shot glasses, perfumer's alcohol or 95% vodka, distilled water.
Oils (drops) — A heart+base: May rose 7, jasmine 5, lychee fragrance oil 4, patchouli 3, vetiver 2, vanilla 4, white musk oil 5, + 4ml alcohol + 0.5ml water. B top: Sicilian orange 8, bergamot FCF 6, + 4ml alcohol + 0.5ml water.
1) Fill A, shake 30s. 2) Fill B, shake 30s. No resting: the split does maceration's job — citrus never sits in the base, so it stays bright.
3) Wear: 2 sprays A on pulse points, wait 1 minute, 1 spray B over it. Orange-bergamot lands fresh, then rose-jasmine-lychee over patchouli-vetiver-vanilla-musk.
Safety: patch-test 24h; FCF bergamot avoids sun sensitivity; flammable, keep from flame; avoid broken skin."""

LAYERED_SOLID = """Layered Solid Coco — 15ml tin, set in 20 minutes
Kit: 15ml tin, mug, spoon, beeswax pellets, coconut oil, dropper.
1) Melt 1 tbsp beeswax + 1 tbsp coconut oil in the mug standing in hot water.
2) Base layer: stir in drops — patchouli 3, vetiver 2, vanilla 4, white musk oil 5, May rose 7, jasmine 5, lychee fragrance oil 4. Pour half into tin; chill 10 min until firm.
3) Top layer: re-melt the rest, stir in Sicilian orange 8 + bergamot FCF 6 drops, pour over the base; chill 10 min.
Wear: warm a fingertip on the top layer, dab pulse points. Citrus first, then the floral heart over a warm musky base — the Coco arc in solid form. No alcohol, no maceration, pocket-proof and spill-proof.
Safety: patch-test 24h; FCF bergamot avoids sun sensitivity; avoid broken skin; keep tin cool."""

KITCHEN_INFUSION = """Kitchen Coco — real peel, petals and vanilla, one afternoon
Kit: jam jar, strainer, coffee filter, 10ml spray bottle, dropper, 95% vodka.
1) In the jar: peel of 1 Sicilian orange (no white pith), 1 tsp dried May rose petals, 1/2 vanilla pod split open, 8ml vodka.
2) Stand jar in warm (not hot) water 2 hours, shaking now and then. Warmth does a week's maceration in one afternoon.
3) Strain through the filter into the spray. Add drops: bergamot FCF 6, jasmine 5, lychee fragrance oil 4, patchouli 3, vetiver 2, white musk oil 5. Shake and wear today.
Real orange, rose and vanilla from the kitchen; bergamot-lychee brightness on top; patchouli-vetiver-musk depth underneath.
Safety: patch-test 24h; FCF bergamot avoids sun sensitivity; flammable, keep from flame; avoid broken skin."""

CITRUS_CAP = """Citrus-Cap Coco — 10ml spray, one afternoon
Kit: 10ml spray bottle, dropper, funnel, glass, perfumer's alcohol or 95% vodka, distilled water.
Essential/fragrance oils (drops) — Top: Sicilian orange 8, bergamot FCF 6. Heart: May rose 7, jasmine 5, lychee fragrance oil 4. Base: patchouli 3, vetiver 2, vanilla 4, white musk oil 5.
1) In glass, add base then heart; swirl 30s — the floral-musk body.
2) Add half the top (4 orange, 3 bergamot), 6ml alcohol, 1ml water. Shake 1 min; funnel into bottle.
3) Rest dark/cool 48h–1 week, shaking daily. Add remaining citrus as a fresh "citrus cap": it revives the bright opening that fades during rest.
4) Shake, label/date; spray pulse points.
Safety: patch-test 24h. FCF bergamot avoids sun sensitivity; flammable — keep from flame; avoid broken skin."""

# (name, text, scores C1..C5)
CANDIDATES = [
    ("twin-vial", TWIN_VIAL, (3, 3, 3, 2, 3)),
    ("layered-solid", LAYERED_SOLID, (3, 3, 2, 3, 3)),
    ("kitchen-infusion", KITCHEN_INFUSION, (3, 2, 2, 3, 3)),
    ("citrus-cap", CITRUS_CAP, (3, 2, 3, 2, 3)),
]

EXPECTED_TOTALS = {
    "twin-vial": 14,
    "layered-solid": 14,
    "kitchen-infusion": 13,
    "citrus-cap": 13,
}


def rank_key(candidate):
    """Deterministic order: total, then C2, C3, C4, C5, C1, then name."""
    name, _text, scores = candidate
    c1, c2, c3, c4, c5 = scores
    return (sum(scores), c2, c3, c4, c5, c1, name)


def select(candidates):
    return max(candidates, key=rank_key)


def validate(winner, incumbent):
    name, text, scores = winner
    assert 1 <= len(text) <= 800, f"winner is {len(text)} chars, limit 800"
    assert text.strip(), "winner must not be only whitespace"
    lowered = text.lower()
    for note in NOTES:
        assert note.lower() in lowered, f"missing note: {note}"
    positions = [text.index(f"{step})") for step in (1, 2, 3)]
    assert positions == sorted(positions), "steps 1) 2) 3) must be in order"
    assert "patch-test" in lowered, "safety note must include a patch test"
    assert "FCF" in text, "safety note must specify FCF bergamot"
    # No resting/maceration wait: the split replaces the incumbent's
    # 48h-1 week rest, so none of its wait instructions may survive.
    for wait in ("48h", "1 week", "rest dark", "shaking daily"):
        assert wait not in lowered, f"winner still waits: {wait}"
    assert "no resting" in lowered, "winner must state there is no resting"
    # The winner must beat the citrus-cap incumbent on sheet total.
    assert sum(scores) > sum(incumbent[2]), (
        f"winner total {sum(scores)} does not beat "
        f"incumbent total {sum(incumbent[2])}"
    )
    return sum(scores) - sum(incumbent[2])


def main():
    for name, text, scores in CANDIDATES:
        assert all(0 <= score <= 3 for score in scores), name
        assert sum(scores) == EXPECTED_TOTALS[name], name
        assert 1 <= len(text) <= 800, f"{name} is {len(text)} chars"
    winner = select(CANDIDATES)
    # Same winner from the reversed table: selection is order-free.
    assert select(list(reversed(CANDIDATES))) == winner
    incumbent = next(c for c in CANDIDATES if c[0] == "citrus-cap")
    margin = validate(winner, incumbent)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(winner[1])
    print(
        f"winner={winner[0]} chars={len(winner[1])} "
        f"total={sum(winner[2])} incumbent_total={sum(incumbent[2])} "
        f"margin={margin}"
    )


if __name__ == "__main__":
    main()
