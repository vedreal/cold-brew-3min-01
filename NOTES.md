# Notes: The 3-Minute Barista Cold Brew Concentrate Formula

Gate: UTF-8 text, 1-180 characters. Judge (specialty roaster, pairwise),
most important first: (1) completeness: exact grams coffee+water, grind cue,
steep time, dilution ratio, one pro secret removing bitterness;
(2) ratio precision in a sensible concentrate zone; (3) repeatability for a
beginner with scale+jar; (4) flavor balance / plausible bitterness secret;
(5) crystal-clear plain English steps, numbers over adjectives.

## Science anchors used

- Concentrate zone: 1:4 to 1:5 coffee:water by weight, diluted before
  drinking. 100g:500g = 1:5, diluted 1:1 gives a strong but sensible cup
  (ice melt softens it further); 1:4 diluted 1:2 lands near 1:12 overall.
- Coarse grind (sea-salt size) limits fines and over-extraction over a long
  cold steep; 16h at a stated 20C is the classic room-temperature window,
  fridge steeps need longer and vary more by fridge.
- Bitterness levers that are concrete, not adjectives: (a) a measured 0.5g
  salt in 500g water (0.1%, about 0.05% after 1:1 dilution) suppresses
  perceived bitterness below the salty threshold; (b) never squeezing the
  paper filter, which forces bitter fines and harsh liquid through.
- Repeatability extras that fit the cap: stir time (10s), cover, exact steep
  temperature, salt placed in the jar at the start (timing unambiguous).

## Candidates (scored 1-5 per criterion, in judge order)

### C1 (179 chars)
"100g coarse sea-salt coffee + 500g cold filtered water (1:5) in jar. Stir 10s, cover, steep 16h at 20C. Paper-filter, never squeeze. Dilute 1:1. Secret: 0.5g salt cuts bitterness."
Scores: completeness 5, ratio 5, repeatability 4, flavor/secret 5, clarity 5 = 24.
Filtered water is nice, but the salt appears only at the end: a beginner
must guess when to add it. That one ambiguity costs repeatability.

### C2 (178 chars)
"100g coarse sea-salt coffee + 500g cold filtered water (1:5) + 0.5g salt in jar. Stir 10s, cover, steep 16h at 20C. Paper-filter, never squeeze. Dilute 1:1. Salt cuts bitterness."
Scores: completeness 4, ratio 5, repeatability 5, flavor/secret 5, clarity 5 = 24.
Salt timing is now exact, but nothing labels it the pro secret, so the
criterion-1 checklist tick is implicit rather than explicit.

### C3 (182 chars, over gate)
"100g coarse coffee (sea salt) + 400g cold water (1:4) in jar. Stir 10s, cover, steep 18h in fridge. Rinsed paper filter, don't squeeze. Dilute 1:2. Secret: 0.5g salt cuts bitterness."
Scores: completeness 5, ratio 5, repeatability 3, flavor/secret 5, clarity 4 = 22, and INVALID (>180).
1:4 + 1:2 is textbook, but "in fridge" hides temperature variance, and it
breaks the cap. Rejected on gate alone.

### C4 (179 chars)
"80g coarse breadcrumb coffee + 400g cold filtered water (1:5), jar. Stir once, cover, steep 16h room temp. Paper-strain, don't press. Dilute 1:1. Secret: 0.5g salt, no bitterness."
Scores: completeness 5, ratio 5, repeatability 3, flavor/secret 4, clarity 4 = 21.
"Stir once" and "room temp" are feel-based; breadcrumb grind is vaguer than
sea-salt; secret timing again unstated.

### C5 (178 chars)
"120g coarse sea-salt coffee + 600g cold filtered water (1:5). Stir 10s, cover jar, steep 16h at 20C. Paper-filter, never squeeze. Dilute 1:1. Secret: 0.5g salt blocks bitterness."
Scores: completeness 5, ratio 5, repeatability 4, flavor/secret 4, clarity 5 = 23.
Same skeleton as C1 with a bigger batch (jar fit less certain) and the same
salt-timing ambiguity; "blocks" overclaims versus "cuts".

### C6 (177 chars)
"Steep 100g coarse sea-salt coffee in 500g cold filtered water (1:5), covered, 16h at 20C. Stir once first. Paper-filter, no squeeze. Dilute 1:1. Secret: 0.5g salt, never bitter."
Scores: completeness 5, ratio 5, repeatability 3, flavor/secret 4, clarity 3 = 20.
Steps arrive out of order (stir after steep is mentioned), "stir once" is
vague, and "never bitter" is an adjective claim instead of a mechanism.

### C7 FINAL (180 chars, exactly at cap)
"100g coarse sea-salt coffee + 500g cold water (1:5) + 0.5g salt in jar. Stir 10s, cover, steep 16h at 20C. Paper-filter, never squeeze it. Dilute 1:1. Secret: salt cuts bitterness."
Scores: completeness 5, ratio 5, repeatability 5, flavor/secret 5, clarity 5 = 25.
Trade made versus C1/C2: dropped "filtered" (a nicety, not a judged part)
to buy both fixes at once: salt is weighed into the jar in sentence one
(exact timing, criterion 3) AND labelled "Secret:" (explicit criterion 1/4
tick). Every number a roaster checks is present and in zone: 100g, 500g,
1:5, 0.5g, 10s, 16h, 20C, 1:1. Two independent anti-bitterness levers
(salt + never squeeze it) in plain ordered steps, zero adjectives spent.

## Self-check

main.py asserts length 1-180, no surrounding whitespace, and presence of
100g / 500g / 1:5 / coarse / 16h / 1:1 / 0.5g salt before writing
/output/entry.txt as UTF-8 with no trailing newline.
