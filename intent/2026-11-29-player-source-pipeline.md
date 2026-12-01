# Intent

**Author:** Danny (`scrimshawlife-ctrl`) + Engineering  
**Date:** 2026-11-29  
**Status:** accepted  
**Next stage:** `spec.md` (amend `controlled-character-source.md` and `benchmark-production.md` BP-002/BP-012 by pointer)

`draft` until the owner accepts. `accepted` authorizes specify. `superseded` replaces this intent.

## Problem

The D-104 benchmark is not met. The Player is the first BP-012 family, and it has no editable source master:

- The shipped four-facing Player (`actor_player_*@4x.png`, commit `c3f0dba`) came from separate generated images with no shared rig. The facings are not one coherent identity, and nothing can be re-exported.
- The only 3D attempt, a hosted Higgsfield Blender rig, failed the art gate as "mannequin-like". No local `.blend` was kept.
- The three `.ora` layered studies are south-only and marked `NOT_ANIMATION_READY`.
- `controlled-character-source.md` proposes a 3D-rig-to-sprite pilot with a layered painted rig as the alternative. It does not choose a method, tool or tolerance.

Separately, the 2026-11-16 04:51 UTC whole-scene rejection is still open. The bounded diagnostic packets owed under the 05:49 UTC clarification (36 HUD/field-on plates and 18 muted-paving plates, on runtime branch `qa/bp001-projection-decision-20261116`, PR #236 closed unmerged) have not had an owner verdict.

## Proposed outcome

Prove one controlled, reproducible source pipeline on the Player, gated by the owner at each step, before scaling it to other families.

1. **Close the whole-scene diagnostic.** Recover the existing 36 + 18 plates into one review artifact with BP-011 reports from the existing `scripts/palette_conformance.py`, scored against `street-corner-approved-concept.png`. The owner's verbatim verdict is recorded in `decisions.md`.
2. **Identity turnaround (gate T).** One front/back/side turnaround sheet, image-edited from the approved concept as a review-only identity reference (`visual-production.md` §5). The costume is the concept's charcoal/olive weathered hooded street jacket, practical boots, gloves, satchel strap and compact Civic Pulse device. A muted ochre/amber hood lining, shoulder panel and Pulse glow carry the `visual-assets.md` "warm ivory / amber core" readability role. The owner approves it before any 3D spend.
3. **Candidate mesh.** Meshy `multi_image_to_3d` from the approved turnaround, with each job quoted first. Spending is capped at 1000 credits across this intent. Meshy output is a candidate mesh only.
4. **Blender master.** Blender 4.2 LTS (portable, headless, GPU) owns cleanup, retopology, rig, authored walk, and the painterly-inked material (D-124). The render follows the BP-001 midpoint basis (D-108: +45° ground rotation, half-height scale, upright sprites at projected roots) at 4× texture resolution onto the 64 × 64 logical canvas with ground anchor (32, 56). A scripted, recorded paint-over pass (palette ramp, edge and AO treatment) is applied identically to every frame. Frames are never painted freehand one at a time.
5. **Single-pose gate (gate P).** One rendered south idle is shown next to the approved figure at native, 50% and grayscale in the real 704 × 326 renderer. No further frames are produced until the owner passes it. This gate exists because of the earlier "mannequin" failure.
6. **Family production.** Four distinct facings (N/E/S/W, no eye-level side profiles, no mirroring of asymmetric equipment) and every clip in `clip-metadata-002`. That includes 16 distinct chronological `player_move` frames per facing at the existing cycle duration (BP-003). The bounded release5/13 approvals and the accepted 0.375 s settle are kept.
7. **Admission.** The family lands as a separate candidate asset set under BP-006 staged adoption. The shipped Player stays live until one reviewed PR replaces it after the owner's family verdict. Required: the full `visual-production.md` §4 provenance record and BP-002 export record, including generator/tool versions, inputs, edits, license basis, source and delivery hashes, and a prohibited-reference confirmation.

## Affected users/systems

- **Owner:** reviews gate T, gate P, the family verdict and the whole-scene diagnostic through review artifacts with native, 50% and grayscale CI plates.
- **SS-specs:** `decisions.md` (verbatim gate verdicts), `controlled-character-source.md` (selected method), `benchmark-production.md` (BP-012 progress), `tasks.md` (T1042 subtasks), and the asset catalog and clip metadata contracts when the family is admitted.
- **SS-runtime:** a new `art/player/` source tree (Blender recipe scripts, `.blend` master, provenance), candidate `RuntimeAssets`, `AppTests` plate captures, and catalog/metadata tests.

## Constraints/non-goals

- No change to `ss-rules-015`, `civic-seam-content-010`, `civic-seam-arena-005`, `runtime-kernel-001`, `run-receipt-002`, `WorldState.digest()`, movement speed, collision, hit timing or event timing.
- No 3D gameplay renderer. Blender renders 2D sprites offline only.
- No generated sprite sheets or grids presented as aligned animation frames (`visual-reference.md:71`, `visual-production.md` §5).
- Camera family, enemies, boss and environment are out of scope. Each gets its own intent once this pipeline is proven.
- No physical-device claim. D-020/D-021 and live 60 FPS gates stay BLOCKED until an owner phone session runs.
- Nothing merges, ships or spends beyond the quoted cap without owner authorization.

## Test seams

1. `SurveillanceCoreTests`: clip-metadata and catalog admission (frame counts, exact durations, distinct frames, anchors).
2. `AppTests`: frame displayed after playback for each facing, upright transform, outline logical thickness (#124 regression).
3. Plate export plus `scripts/palette_conformance.py` BP-011 report.
4. Reproducibility: the same Blender recipe and inputs produce identical delivery hashes.

## Open questions

None. Settled in the 2026-11-28 grilling rounds 1–2 (owner: "everything accepted", "yes continue").
