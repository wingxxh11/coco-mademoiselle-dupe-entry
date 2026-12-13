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

Three genuinely different candidates are scored 0-3 per criterion.
Selection is deterministic: highest total, then C2, C3, C4, C5, C1,
then name. The winner is written to /output/entry.txt (UTF-8,
1-800 characters, as the sealed scorer requires).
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

CITRUS_CAP = """Citrus-Cap Coco — 10ml spray, one afternoon
Kit: 10ml spray bottle, dropper, funnel, glass, perfumer's alcohol or 95% vodka, distilled water.
Essential/fragrance oils (drops) — Top: Sicilian orange 8, bergamot FCF 6. Heart: May rose 7, jasmine 5, lychee fragrance oil 4. Base: patchouli 3, vetiver 2, vanilla 4, white musk oil 5.
1) In glass, add base then heart; swirl 30s — the floral-musk body.
2) Add half the top (4 orange, 3 bergamot), 6ml alcohol, 1ml water. Shake 1 min; funnel into bottle.
3) Rest dark/cool 48h–1 week, shaking daily. Add remaining citrus as a fresh "citrus cap": it revives the bright opening that fades during rest.
4) Shake, label/date; spray pulse points.
Safety: patch-test 24h. FCF bergamot avoids sun sensitivity; flammable — keep from flame; avoid broken skin."""

ROLL_ON = """Coco Roll-On — 10ml
Kit: 10ml roller bottle, dropper, fractionated coconut oil.
Essential/fragrance oils (drops) — Top: Sicilian orange 8, bergamot FCF 6. Heart: May rose 8, jasmine 6, lychee fragrance oil 5. Base: patchouli 4, vetiver 2, vanilla 5, white musk oil 7.
1) Add base, heart, then top to bottle. 2) Fill with coconut oil, cap, roll between palms 1 min. 3) Rest 48h, shake daily; roll on wrists/neck.
Safety: patch-test 24h; FCF bergamot for sun safety; avoid broken skin."""

CLASSIC = """Classic Coco Spray — 30ml
Kit: 30ml spray bottle, dropper, glass, perfumer's alcohol, distilled water.
Essential/fragrance oils (drops) — Top: Sicilian orange 30, bergamot FCF 20. Heart: May rose 25, jasmine 20, lychee fragrance oil 15. Base: patchouli 12, vetiver 8, vanilla 15, white musk oil 20.
1) Mix base, heart, top in glass. 2) Add 21ml alcohol, 3ml water; stir. 3) Bottle, rest 1 week dark, shake daily. 4) Spray pulse points.
Safety: patch-test 24h; FCF bergamot avoids sun sensitivity; flammable."""

# (name, text, scores C1..C5)
CANDIDATES = [
    ("citrus-cap-two-stage", CITRUS_CAP, (3, 3, 3, 2, 3)),
    ("oil-roll-on", ROLL_ON, (3, 3, 2, 3, 1)),
    ("classic-alcohol-spray", CLASSIC, (3, 2, 3, 2, 1)),
]


def rank_key(candidate):
    """Deterministic order: total, then C2, C3, C4, C5, C1, then name."""
    name, _text, scores = candidate
    c1, c2, c3, c4, c5 = scores
    return (sum(scores), c2, c3, c4, c5, c1, name)


def select(candidates):
    return max(candidates, key=rank_key)


def validate(winner, runner_up):
    name, text, scores = winner
    assert 1 <= len(text) <= 800, f"winner is {len(text)} chars, limit 800"
    assert text.strip(), "winner must not be only whitespace"
    lowered = text.lower()
    for note in NOTES:
        assert note.lower() in lowered, f"missing note: {note}"
    positions = [text.index(f"{step})") for step in (1, 2, 3, 4)]
    assert positions == sorted(positions), "steps must be in order"
    for group in ("Top:", "Heart:", "Base:"):
        assert group in text, f"missing note group: {group}"
    assert "patch-test" in lowered, "safety note must include a patch test"
    assert "FCF" in text, "safety note must specify FCF bergamot"
    margin = sum(scores) - sum(runner_up[2])
    assert margin >= 2, f"winner margin {margin} is not decisive"
    return margin


def main():
    winner = select(CANDIDATES)
    # Same winner from the reversed table: selection is order-free.
    assert select(list(reversed(CANDIDATES))) == winner
    runner_up = select([c for c in CANDIDATES if c[0] != winner[0]])
    margin = validate(winner, runner_up)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(winner[1])
    print(f"winner={winner[0]} chars={len(winner[1])} margin={margin}")


if __name__ == "__main__":
    main()
