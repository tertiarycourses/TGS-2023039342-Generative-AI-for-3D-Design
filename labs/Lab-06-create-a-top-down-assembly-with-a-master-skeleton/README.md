# Lab 06 — Create a Top-Down Assembly with a Master Skeleton

**Level:** Advanced  
**Objective:** Use a master layout to coordinate parts and propagate controlled design changes (A4, A5).  
**Tools:** Fusion components, construction geometry, assembly context, parameters

## Scenario

A top-down mount assembly driven by master interface sketches and shared parameters.

## What to submit

- Current Fusion file or instructor-approved evidence export
- Completed REQUIREMENTS.csv and EVIDENCE-LOG.csv
- Completed printable checklist
- Updated design-review presentation and PDF

## Detailed instructions

1. Duplicate the bottom-up assembly and save it as A06_Top_Down_Sensor_Mount.
2. Create a Master_Layout component with sketches for the mounting plane, pivot axis, sensor envelope, and motion envelope.
3. Add shared parameters for pivot_height, arm_length, cradle_od, and service_clearance.
4. Edit the Base in context and reference only the master mounting and pivot geometry.
5. Edit the Arm in context and drive its pivot spacing and length from the master skeleton.
6. Edit the Cradle from the master sensor envelope while keeping its internal production features local.
7. Audit projected geometry and remove accidental references to transient edges.
8. Change arm_length and cradle_od at the master level and regenerate the complete assembly.
9. Repeat joint, interference, and drawing update checks; log every downstream impact.
10. Present the bottom-up versus top-down trade-off and the change-propagation result.

## Acceptance test

A master-parameter change updates all three major components without circular references or unexplained errors.

## Supporting reference video

The user-supplied Fusion generative-design tutorial playlist may be used as optional reinforcement:
https://www.youtube.com/playlist?list=PLEzzQIuBvBkr7tNcgERS9IIxLSPbb8A6M

## Sample presentation

Open the supplied SAMPLE-Axx-DESIGN-REVIEW.pptx to see a five-slide evidence story. Replace the sample statements with your verified Fusion evidence; do not copy unverified claims.