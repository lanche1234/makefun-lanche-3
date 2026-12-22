import os

TEXT = """An original blend inspired by J'adore's public notes, not a copy of its formula. Makes one 10 ml bottle: a creamy white-floral heart, a bright pear opening and a warm musky trail.
Base: 5 drops vanilla, 4 drops musk, 3 drops cedar, 3 drops blackberry.
Heart: 4 drops jasmine, 3 drops tuberose, 2 drops rose, 2 drops lily-of-the-valley, 1 drop freesia, 1 drop orchid, 2 drops plum, 1 drop violet.
Top: 2 drops pear, 1 drop melon, 1 drop magnolia, 2 drops peach, 1 drop mandarin, 2 drops bergamot.
Carrier: 160 drops (8 ml) 95% alcohol.
Add the base drops to the alcohol and swirl gently. Add the heart drops, swirl, then the top drops. Cap and shake 30 seconds.
Macerate 2 weeks in a cool, dark cupboard, shaking daily.
Patch test: dab one drop on your inner forearm, wait 24 hours, and stop if you see redness or itching."""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
    fh.write(TEXT + "\n")
