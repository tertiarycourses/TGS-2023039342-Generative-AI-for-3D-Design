# Lab 03 — Build a Fully Constrained Parametric Mounting Plate

**Level:** Foundation  
**Objective:** Generate a machine part from sketches, curves, primitives, and named design intent (A2, A3).  
**Tools:** Fusion Sketch and Solid tools, Generative AI chat tool, PowerPoint

## Scenario

A fully constrained mounting plate with configurable pattern, slot, fillet, and thickness.

## What to submit

- Current Fusion file or instructor-approved evidence export
- Completed REQUIREMENTS.csv and EVIDENCE-LOG.csv
- Completed printable checklist
- Updated design-review presentation and PDF

## Detailed instructions

1. Create and save a new component named Mounting_Plate; activate it before sketching.
2. Create named parameters plate_w, plate_h, plate_t, edge, slot_l, slot_w, and corner_r.
3. Sketch a centre rectangle at the origin and dimension it with plate_w and plate_h.
4. Add one mounting hole and constrain it from two orthogonal edges using edge.
5. Mirror the hole across the sketch axes to create a symmetric four-hole pattern.
6. Create a centre slot with slot_l and slot_w and constrain it symmetrically to the origin.
7. Confirm the sketch is fully constrained, then extrude the profile by plate_t as a new body.
8. Apply corner fillets driven by corner_r and inspect the feature order in the timeline.
9. Change plate_w and slot_l to the challenge values; resolve any lost reference or invalid feature.
10. Record the parameter table, final orthographic views, and timeline in the sample presentation.

## Acceptance test

Two parameter changes regenerate the part without warnings and preserve symmetry and hole location intent.

## Supporting reference video

The user-supplied Fusion generative-design tutorial playlist may be used as optional reinforcement:
https://www.youtube.com/playlist?list=PLEzzQIuBvBkr7tNcgERS9IIxLSPbb8A6M

## Sample presentation

Open the supplied SAMPLE-Axx-DESIGN-REVIEW.pptx to see a five-slide evidence story. Replace the sample statements with your verified Fusion evidence; do not copy unverified claims.