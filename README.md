# Generative AI for 3D Design

A four-day WSQ course in Autodesk Fusion. Learners connect Claude Code to Fusion, then take one product from a client's email to an approved design: parts, assembly, exploded view, service film, drawings with GD&T and a generative design study.

| Course detail | Information |
|---|---|
| Course code | `TGS-2023039342` |
| Programme | WSQ |
| Duration | 4 days (32 hours) |
| Current release | `v7.0` (25 December 2026) |
| Registration | [View course details and register](https://www.tertiarycourses.com.sg/wsq-generative-ai-for-3d-design.html) |
| Funding | Up to 70% SkillsFuture course fee funding for eligible Singapore Citizens and PRs. Eligibility and terms apply — see the course page. |

![Generative AI for 3D Design courseware cover](screenshot.png)

## About the course

Every lab works on the same product: an adjustable sensor mount with nine parts for a fictional client, Harbour Vision Systems. Claude Code plans the work, runs small scripts in Fusion and checks the model. The learner approves each step and owns the design.

## What is new in v7.0

- Claude Code works inside Autodesk Fusion through Autodesk's own [Fusion MCP server](https://help.autodesk.com/view/fusion360/ENU/?guid=ADSKMCP_FusionDesktopMcp_autodesk_fusion_mcp_server_html).
- Learners generate an exploded view from a prompt and a table. Every lab also has a route by hand.
- Each lab folder has CAD files, data and, where needed, a Python script that the learner can read.
- A [Lab Prompts page](prompts/index.html) copies any prompt in one click. Download the folder and open it in a browser.

## Learning outcomes

- LO1: Conceptualize machine part designs in alignment with international and industry drawing standards to meet functional requirements.
- LO2: Generate CAD models for machine parts using analytical techniques and CAD applications.
- LO3: Create assemblies and drawings focusing on top-down and bottom-up methodologies.
- LO4: Produce exploded views and animations for assemblies using Fusion 360.
- LO5: Apply GD&T principles to produce detailed and standardized drafts and models.
- LO6: Create and review orthographic models applying material selection principles for design improvements.

## Topics covered

1. AI-Assisted Machine Part Design and Conceptualization
2. Generative AI for Sketching and 3D CAD Modeling
3. AI-Assisted Assembly Design and Modeling
4. Creating Exploded Views and Assembly Animations with AI
5. AI-Assisted GD&T and Standardized Technical Drawings
6. Orthographic Modeling, AI-Based Review and Design Optimization

## Labs

- [Lab 01: Turn a Business Need into an AI-Grounded Design Brief](labs/Lab-01-turn-a-business-need-into-an-ai-grounded-design-brief/)
- [Lab 02: Conceptualize a Machinable Load-Path Bracket](labs/Lab-02-conceptualize-a-machinable-load-path-bracket/)
- [Lab 03: Build a Fully Constrained Parametric Mounting Plate](labs/Lab-03-build-a-fully-constrained-parametric-mounting-plate/)
- [Lab 04: Create an AI-Assisted Sensor Housing with Solid and Form Tools](labs/Lab-04-create-an-ai-assisted-sensor-housing-with-solid-and-form-tools/)
- [Lab 05: Build a Bottom-Up Adjustable Sensor Mount Assembly](labs/Lab-05-build-a-bottom-up-adjustable-sensor-mount-assembly/)
- [Lab 06: Create a Top-Down Assembly with a Master Skeleton](labs/Lab-06-create-a-top-down-assembly-with-a-master-skeleton/)
- [Lab 07: Create an Exploded View for Assembly and Service](labs/Lab-07-create-an-exploded-view-for-assembly-and-service/)
- [Lab 08: Animate Assembly Motion and Produce a Design-Review Story](labs/Lab-08-animate-assembly-motion-and-produce-a-design-review-story/)
- [Lab 09: Apply Functional Datums and GD&T to the Mounting Plate](labs/Lab-09-apply-functional-datums-and-gd-t-to-the-mounting-plate/)
- [Lab 10: Produce a Standardized Part and Assembly Drawing Pack](labs/Lab-10-produce-a-standardized-part-and-assembly-drawing-pack/)
- [Lab 11: Compare Materials, Mass Properties, and Product Renders](labs/Lab-11-compare-materials-mass-properties-and-product-renders/)
- [Lab 12: Set Up and Evaluate a Fusion Generative Design Study](labs/Lab-12-set-up-and-evaluate-a-fusion-generative-design-study/)
- [Lab 13: Mini Capstone: AI-Assisted Adjustable Sensor Mount](labs/Lab-13-mini-capstone-ai-assisted-adjustable-sensor-mount/)

Each lab folder holds the instructions as a PDF, a checklist, a review deck template, data, any scripts, and an empty `outputs/` folder. The file `labs/CLAUDE.md` gives Claude Code the working rules for the labs.

The scripts were checked against Autodesk's API reference and a simulated Fusion, not inside Fusion itself. Save a version of your design before you run one. The functions that move parts and publish video are [preview functions](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/WhatsNew.htm) that Autodesk may still change.

## Courseware package

| Item | Files |
|---|---|
| Slide deck (v7.0) | [PPTX](<courseware/Generative AI for 3D Design-v7.0.pptx>) · [PDF](<courseware/Generative AI for 3D Design-v7.0.pdf>) |
| Learner Guide | [DOCX](<courseware/LG-Generative AI for 3D Design.docx>) · [PDF](<courseware/LG-Generative AI for 3D Design.pdf>) |
| Lesson Plan | [DOCX](<courseware/LP-Generative AI for 3D Design.docx>) · [PDF](<courseware/LP-Generative AI for 3D Design.pdf>) |
| Lab Prompts page | [prompts/index.html](prompts/index.html) |
| Source coverage | [SOURCE-COVERAGE.md](courseware/SOURCE-COVERAGE.md) |

The slide deck includes the "Login to LMS and Download Course Material" slide showing how learners sign in to the Tertiary Infotech LMS to download the course material.

## Public/private distribution boundary

Published here: the slide deck, Learner Guide, Lesson Plan, labs and prompts. Withheld: the confidential WA and PP papers and answer keys (`assessment/`), the Facilitator Guide and Assessment Plan, source references (`reference/`), credentials and `.env` files, and superseded versions (`courseware/archive/`).

## Attribution

© 2026 Tertiary Infotech Academy Pte Ltd. Course registration and official delivery information: https://www.tertiarycourses.com.sg/wsq-generative-ai-for-3d-design.html
