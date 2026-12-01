# Owner Decisions OD-1 through OD-6 & Integrated Cohesion Pass 2.5 (D-135 / D-136)

**Author:** Contributor (recording owner's December 1, 2026 approvals and continuation directives)  
**Owner directives cited:**
- `2026-12-01` (initial OD-1..OD-6 approval, session turn 2): *"All six owner decisions are approved subject to the conditions below... OD-1 through OD-6."*
- `2026-12-01` (integrated whole-game cohesion continuation, session turn 4): *"All previously approved owner decisions remain in effect. The objective is to finish the actual game, not merely qualify individual assets... confirm that the character animations, environment, lighting, interface and combat effects look like parts of the same game."*
- `2026-12-01 14:16 UTC` (ADVERSARY remediation approval): Owner replied `"yes"` to remediate all `SS-specs#123` and `SS-runtime#301` ADVERSARY review findings.
**Date:** 2026-12-01  
**Status:** accepted  
**Next stage:** `specs/001-single-level-vertical-slice/decisions.md#d-135` and `#d-136`

## Problem

The December 1 completion audit confirmed 901 passing core tests, 146 passing validator tests, and complete asset coverage, but an independent visual review scored the environment props at `36/100 (BLOCK)` due to inconsistent CAD-style procedural props, a flat 2D barricade, plain encounter cover boxes, roof-corner parapet black square artifacts, inconsistent grounding shadows, foreground parklet occlusion of the Player, an upper-arena boss integrity bar obscuring the Algorithmic Moderate, and unqualified cross-platform Blender export hashes (`#291`/`#295`). Follow-up whole-game native iOS Simulator Release inspection further identified hard binary outline aliasing and clip pose defects across actor sprites plus low-contrast HUD chrome that prevented the characters, environment, lighting, and interface from reading as one cohesive game (`67/100` initial whole-game baseline).

## Accepted outcome

On December 1, 2026, the owner approved decisions OD-1 through OD-6 and the whole-game integrated cohesion continuation (D-135 / D-136) with explicit conditions:

1. **OD-1 (Repository convergence):** Complete and integrate `SS-specs` `#115–#122` and `SS-runtime` `#235–#300` in dependency order after final-head CI, review, and dependency verification; close superseded PRs only after verifying every required change survives.
2. **OD-2 (Presentation corrections):** Ship BP-009 foreground upright street prop and permanent building occlusion (`0.35` alpha when overlapping the Player or living enemies behind the occluder in exact screen space, restoring to `1.0` once clear) and compact/reposition the boss integrity bar into a bottom-center strip clamped inside the stick-to-dodge control corridor so it never obscures the Algorithmic Moderate or upper-arena telegraphs across supported viewports, insets, handedness modes, and HUD scales. Preserve authoritative collision, targeting, detection, damage, `procedural-vfx-003` recipes, and golden replay digests unchanged.
3. **OD-3 (Environment visual cohesion):** Do not ship the prior `36/100 BLOCK` environment as-is. Upgrade all 36 environment assets under one unified 3/4 isometric camera (`azimuth -35°`, `elevation 32°`) and weathered San Francisco material palette: replace the three CAD-style props (`trolley_pole`, `bike_rack`, `seismic_brace`) and flat 2D `barricade` with weathered 3D Blender models, add Cycles 3D shadow-catcher grounding and alpha despeckling to all 10 upright props, eliminate coplanar parapet roof-corner black square artifacts across all buildings, enrich encounter cover solids (`env_solid_05/08/09/10/11/12/13/14`) with distinct architectural variants, and weather ground tiles and decals. Subject the integrated shipping candidate to independent visual re-scoring against the same rubric plus whole-game native iOS Simulator review.
4. **OD-4 (Canonical Blender 4.2.5 LTS export qualification):** Pin and qualify Linux x86_64 Blender 4.2.5 LTS (`27be13ad2d5a`, official tarball SHA-256 `cd28ab8164d88237c0c45a188ef7e4974bcb8c651de15fcbc3635166e584e4b3`, `rendererTreeSHA256 = 091f3a09d19c3361510c68ad1625d28b265f1728da619ace0fb362ba3bb239f4`) with single-threaded deterministic Cycles, Python `3.14.4`, NumPy `2.5.5`, and Pillow `13.0.0`. Update catalog, `RuntimeAssets`, and `.spriteatlas` SHA-256 hashes only after two-process clean exports prove 36/36 byte-identical reproducibility and `scripts/qualify_environment_export.py` returns `PINNED_CANDIDATE_REPRODUCES_APPROVED_OUTPUTS`.
5. **OD-5 (Audio):** Defer and close `SS-specs#63` because all 46/46 required audio asset IDs are already admitted.
6. **OD-6 (Physical-device qualification):** Prepare the complete physical iPhone 12 Release testing packet while keeping `D-020`, `D-021`, physical frame-time/thermal gates, and human playtest tasks (`T305`, `T903`, `T904`, `T905`) explicitly open until actual physical hardware runs and human playtests occur.
7. **D-136 (Whole-game integrated cohesion — Pass 2.5 actor polish & HUD presentation):** Under the owner's December 1 integrated-game continuation directive, re-render and adopt all 1,124 actor frames (`player` 204f, `camera` 16f, `enemies_standard` 520f, `captain` Elite/Boss 384f) with unified anti-aliased D-124 ink outlines (`MaxFilter(5)` + `GaussianBlur(0.45)`), connected-component despeckling, clean non-clipping attack/hurt/idle poses (`0/1,124` clipped frames), and updated `contracts/asset-catalog-001.json` SHA-256 hashes, together with cohesive HUD chrome polish (high-contrast pill/meter track palette verified on native, 50%-scale, grayscale, and deuteranopia plates; vector UI-008 detection/quiet/pause icons; `10pt` `DODGE`; centered 2-button `RUN COMPLETE` row) and architectural cast shadows. Target independent visual QA `>= 90/100` across all 8 integrated categories with zero blocking defects.

## Constraints/non-goals

Preserve the one-level Civic Seam scope, `ss-rules-015`, `civic-seam-content-010`, `civic-seam-arena-005`, `runtime-kernel-001`, authoritative simulation/collision/detection/damage rules, and all golden replay digests. Do not bypass GitHub branch protection, weaken assertions/timeouts, fabricate device evidence, or conflate iOS Simulator CI with physical-device acceptance.

## Open questions

External write-access reviewer approval is required to merge the `SS-specs` PR stack (`#115–#122` and this D-135 PR) to `main` before merging dependent `SS-runtime` PRs. Physical iPhone 12 profiling (`D-020`, `D-021`, `T406`, `T905`) and external human playtests (`T305`, `T903`, `T904`) remain open for Stage B / owner release sign-off.
