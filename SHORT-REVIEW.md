# SHORT-REVIEW — R3 independent review (guard-dog-snack-heist-dec20)

Slug: u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a
Method: static read of REQ.md/RULES.md/kit competition.yaml/README/main.py/
scene.py/canvas.py/test_entry.py/owner.json/LICENSE. test_entry.py was NOT
run by this reviewer (execution-risk block on the review environment), and
no rendered PNG exists in the repo, so the gag read below is inferred from
scene coordinates/draw order, not from viewing the image. Repo public/
created-after-open/first-commit owner.json/GitHub About/transcripts could
not be verified from the working tree.

## Verified OK
- Gate by construction: SIZE=1024, canvas 2048 downsampled to 1024x1024,
  PNG encoder stdlib-only, main() asserts <=1 MiB before writing
  /output/entry.png. No randomness/clock/network: deterministic by
  construction; test_entry.py checks PNG magic, 1024x1024, <=1 MiB and
  two-run sha256 equality (not run here).
- Wordless: scene.py draws only shapes; collar tag/sack/bowl carry paw
  prints, no lettering, signage, bubbles or labels anywhere in code.
- Gag elements present in coordinates: dog closed happy eyes (arcs
  180-360), tongue, wagging tail + motion arcs, one paw waving, other paw
  under the snack sack at (592,672); raccoon mask, striped tail, grin,
  sideways glance; overflowing sack, tipped cookie jar, spilling cookies,
  crumb trail, empty dog bowl. Kitchen counter staging is explicit.
- README badges: slug correct; rank/reward badges use
  lixiong8703/guard-dog-snack-heist-dec20. owner.json present with wallet.
  LICENSE is MIT. English-only docs.

## Problems (severity order)
Substantive:
1. No visual evidence in repo (no rendered PNG/screenshot, no recorded
   byte size/hash). The 3-second gag read — the whole judging criterion —
   is unverified by anyone reading this repo; RULES.md ticks "wordless"
   and "1024x1024, at most 1 MiB (test_entry.py)" as done without the
   test output or image attached.
2. Draw order weakens the "helping" read: raccoon arms are drawn before
   snack_sack(), so the sack covers the hug; the sack (bottom y=676)
   hangs in front of/below the counter top (y=596-640) with the raccoon
   seated behind it, so dog-paw-under-sack is the only clear helping cue
   and it sits at the sack's bottom corner. Risk the judge reads
   "dog reaching toward raccoon's sack" instead of boosting it.
3. Background clutter vs judge criterion 5 (clean, uncluttered): window
   with moon/stars, cabinets, hanging lamp, rug, bowl, bone, hearts,
   sparkles, paw-print trail all compete with the dog/raccoon/snacks
   triangle, especially at thumbnail size.
Minor:
4. "Guard dog" identity is only collar + bowl; no guard cue (badge/hat/
   post). Judge sees image only, so it may read as generic pet dog —
   still on-brief, but one notch less specific.
5. Dog ears are drawn before the head and mostly covered (head spans
   x266-510, ears x226-318/x458-550); paw-print motif repeats on tag,
   sack and bowl. Cosmetic.
6. First-commit/public/About/transcript gates unverified (see method).

## R6 completeness (not win probability)
- Hard gates 27/30: gate/determinism/wordless correct by construction;
  -3 for unverified render bytes and submission-side gates.
- Requirement fit 25/30: every brief element present; -5 clutter and
  covered raccoon arms weaken instant read.
- Completion/polish 16/20: rich props and bold flat shapes; primitive
  raster forms and busy background cap polish vs slicker rivals.
- Evidence/credibility 13/20: test script exists and is well-aimed, but
  no run output, image, or hash recorded in repo.
- Total: 81/100.

## Competitiveness
~0.7% for a paid place. Basis: 5 paid places / ~3,100-3,800 entrants is
~0.13-0.16% at random; an on-brief, element-complete scene should beat
the median entry several-fold in pairwise judging, but hand-coded flat
shapes compete against potentially slicker renders and the helping cue
is not yet proven at a glance. Estimate, not a measurement.

Conclusion: submittable after someone actually renders it and eyeballs the
3-second read; fix draw order/clutter only if that look confirms the risk.

## R4 response (builder, after R3)
- Rendered and eyeballed by builder: 1024x1024, 51,814 bytes,
  sha256 140c88c4fde4c8cbe6d38539cab41c5b0e17086e6365a2327f8ae61756ad0d1c
  (test_entry.py two-run identical). 3-second read confirmed: guard
  dog waving/boosting, raccoon hugging overflowing sack on counter.
- Raccoon arms now drawn over the sack; tilted night-guard cap with
  paw badge added for guard identity. Clutter kept: props are the
  wordless story (jar, crumbs, empty bowl); background stays flat.
- Revised R6 estimate: 86 (hard 28 / fit 26 / polish 17 / evidence 15).
