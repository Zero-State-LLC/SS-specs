# Intent

**Author:** Danny (`scrimshawlife-ctrl`) + Engineering  
**Date:** 2026-11-28  
**Status:** accepted  
**Next stage:** `spec.md`

`draft` until the owner accepts. `accepted` authorizes specify. `superseded` replaces this intent. Do not list Grok Bot skills or CI policy here; bind those from `AGENTS.md` in `spec.md` by pointer only.

## Problem

`SS-001` currently defines a single terminal qualification boundary (`EXPANSION_GATE_PASSED` in `acceptance.md`), which blocks on physical `D-020` iPhone hardware (`B-002`, `C-001`–`C-007`, `D-021` on a physical iPhone 12, physical `T1050` phone-call/interruption checks) and five external human playtesters (`T903`, `T904`, `G-001`–`G-007`). Before distributing an internal TestFlight or pre-device candidate build—or when engineering iterates without physical A14 hardware connected—there is no formal, machine-verifiable **pre-release qualification gate** that separates what emulated iOS Simulator profiles, cross-architecture `x86_64`/`arm64` replay execution, scripted `ss-rules-015` bot pacing sweeps, and whole-scene visual review plates *can* prove from what only physical silicon and external human participants can prove.

Without an explicit two-stage split, contributors face an unhelpful binary: either leave pre-device readiness unmeasured (`EXPANSION_GATE_NOT_COMPUTABLE` across 80+ items) or risk diluting `D-080` / `D-021` / `Gate G` honesty.

## Proposed outcome

1. Define a two-stage qualification contract (**D-128**):
   - **Stage A — Emulated Pre-Release & TestFlight Qualification (`STAGE_A_QUALIFIED` / `STAGE_A_FAILED` / `STAGE_A_PENDING`):** Certifies that a build is ready for TestFlight distribution, owner visual review, and physical-device/external-playtest handoff without claiming physical thermal/RAM/frame-time or human comprehension closure. Requires:
     1. All automated functional, determinism, arena, accessibility, bundle-hygiene (`0` duplicate/orphaned `RuntimeAssets` PNGs in shipping `Release`), and `run-receipt-002` (`F-018`) gates passing;
     2. Cross-ISA deterministic replay parity across `arm64` (macOS + iOS Simulator) and `x86_64` (`linux/amd64` Swift 6 container) on `RM-001` × 3, `kernel-vectors-001`, `complete-run-vectors-001`, and a full piloted encounter-graph run;
     3. Four-profile iOS Simulator matrix qualification (`667 × 375` SE 3rd-gen class, `844 × 390` iPhone 12/standard floor viewport, `852 × 393` current standard Dynamic Island viewport, and ProMotion-class viewport locked to 60 Hz) covering 3 consecutive complete `GameScene` runs (`-SSQA`), a 20-restart soak across run phases (`C-010` emulated), foreground/background and audio-session interruption cycles (`T1050` emulated), left/right handedness on SE (`F-010`), and 200% Dynamic Type layout (`F-008`);
     4. Scripted `ss-rules-015` bot pacing sweep (`seeds 1–40 × 3 upgrades` across `firstRun`, `competent`, `stealth`, and `loud` profiles) recording legal win rates and verifying competent winning run median inside `5–8` minutes (`E-011` / `T305` scripted baseline);
     5. Exported whole-scene visual review plates from the shipping `GameScene` / `WorldRenderer` / `HUDRenderer` (`704 × 326` native, `50%` scale, grayscale, and deuteranopia simulation across quiet, legal-encounter, and dense legal-encounter compositions with HUD/field-on), with an explicit `ownerVisualReviewApproved` input separating technical plate generation from owner visual acceptance;
     6. Zero open severity-1 or severity-2 defects (`DefectRegistry`).
   - **Stage B — Physical Device & External Playtest Expansion Gate (`EXPANSION_GATE_PASSED` / `EXPANSION_GATE_FAILED` / `EXPANSION_GATE_NOT_COMPUTABLE`):** Unchanged canonical authority for authorizing a second level or closing `SS-001` release gates. Requires Stage A plus physical `D-020` arm64 iPhones (`D-080`, `B-002`), physical iPhone 12 frame-time/thermal/memory capture settling `D-021` (`T406`, `T606`, `T905`, `C-001`–`C-007`), physical `T1050` call/Control Center check, human `T305` pacing, and `>= 5` external human participants (`T903`, `T904`, `G-001`–`G-007`).
2. Preserve unchanged gameplay rules (`ss-rules-015`), content (`civic-seam-content-010`), arena (`civic-seam-arena-005`), replay schema (`runtime-kernel-001`), receipt schema (`run-receipt-002`), and all golden digests.

## Affected users/systems

- **Owner / Release operator:** Gains an explicit, machine-checked `Stage A` readiness verdict plus exported visual review plates and `ss-rules-015` pacing tables before running physical iPhone or TestFlight sessions.
- **Specification artifacts:** `decisions.md` (`D-128`), `acceptance.md` (§ Stage A pre-release qualification), `plan.md`, and `docs/review/T305/` (`ss-rules-015` scripted pacing evidence).
- **Runtime & CI:** `SurveillanceCore/Acceptance/StageAQualification.swift`, `scripts/docker_swift_test.sh` (`x86_64` Linux Swift 6 runner), `AppTests/WholeScenePlateExportTests.swift`, `AppTests/SimulatorMatrixQualificationTests.swift`, and artifact upload in the existing `.github/workflows/ci.yml`.

## Constraints/non-goals

- Do **not** authorize a second level, additional weapon, character, campaign framework, or meta-progression (`000-constitution.md` Article V).
- Do **not** weaken `D-080`, `D-020`, `D-021`, `Gate C`, `Gate G`, or `benchmark-production.md#whole-scene-review-contract`: Simulator runs and bot pilots remain Stage A evidence and never mark physical-device or human-playtest checkboxes `[x]` in `tasks.md` or `acceptance.md`.
- Do **not** alter `WorldState.digest()`, RNG streams, or any golden replay vector.

## Open questions

None for Stage A definition; `D-020` physical device selection and `D-021` physical iPhone 12 ceilings remain `DECISION_PENDING` under Stage B.

## Verified claims

- `SurveillanceCore` and `SurveillanceAutopilot` have zero Apple UI framework dependencies and compile cleanly on both `arm64` Darwin and `x86_64` Linux under Swift 6 (`scripts/test_architecture_governance.py`, `Package.swift`).
- `D-080` (`decisions.md`) defines "supported architecture" for Stage B (`B-002`, `B-016`) as `arm64` on a physical `D-020` device and classifies macOS/Simulator runs as development evidence.
- `acceptance.md` (`### Whole-scene acceptance clarification, 2026-11-16`) requires separating technical verification, coordinator visual review, owner acceptance, and production admission.

## Assumed claims

- None; owner explicitly selected the `D-128` Stage A / Stage B split alongside visual-plate export, 4-profile Simulator soak, `ss-rules-015` bot pacing sweep, and Linux Docker `x86_64` runner on 2026-11-28.
