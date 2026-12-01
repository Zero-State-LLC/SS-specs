# Acceptance and Expansion Gates

## D-134 evidence clarification

[Readability reconciliation](readability-reconciliation.md) adds verification cases to existing T1058/BP-007/BP-009 scope, not new registry gates. Require mine warning boundary/annulus tests plus unchanged actual damage and replay checks; native HUD geometry and before/after captures across supported layouts; source-attributed, authored-scale prop comparisons; and fully pinned canonical export identity with repeated byte-identical approved outputs. Missing provenance or any expected-hash mismatch leaves canonical reproduction unqualified. Other platforms are separately reported, never treated as canonical passes. No synthetic test, decoded image or environment pin substitutes for native visual, physical-device or human acceptance. Existing Player approval remains intact; new visual changes require their own review.

Status: BASELINE  
Feature: SS-001

## Evidence rule

Each criterion requires a linked test, replay fixture, measurement, review plate, device capture, or recorded playtest result. A verbal assertion is not evidence.

## Gate A — Functional completion

- [ ] A-001 A clean install can start, complete, restart, and complete another run; Release movement and Dodge pass PC-009 (D-102).
- [ ] A-002 All seven journey spaces are present and connected.
- [ ] A-003 Camera regions match authoritative detection.
- [ ] A-004 Blocking geometry reliably interrupts Camera detection.
- [ ] A-005 Exposure and every Detection State transition are communicated, including named-pulse transitions EX-017–EX-020 (D-102).
- [ ] A-006 Standard enemies never spawn inside blocking geometry or protected Spawn Alley.
- [ ] A-007 Damage always has a visible or communicated source.
- [ ] A-008 All three upgrades materially change play and complete the level.
- [ ] A-009 Captain defeat reliably unlocks Extraction.
- [ ] A-010 Extraction countdown visibly resets when the Player leaves.
- [ ] A-011 Terminal events occur once and obey documented precedence.
- [ ] A-012 Verify FR-045 separately at each boundary: (1) success, failure and invalid diagnostic receipt records contain the required fields and conform to the receipt schema, with failed/invalid receipt production required when state can be serialized; (2) each terminal card shows only the approved run-shell.md § 11–12 rows under its outcome, using highest Detection State rather than numeric Exposure, the success-only ghost rule (RS-017), and earned medals with the specified NEW marking and omission rules (RS-018–RS-024); (3) Share follows RS-016 and RS-041–RS-042, with no seed, receipt or identifier; (4) rehearsal uses only its Court-time card, offers no Share and archives no receipt (RS-036).
- [ ] A-013 Exactly eight standard Cameras are deterministically selected from authored sockets; the same seed/version reproduces them and their transforms/fields remain fixed for the run.
- [ ] A-013A Every standard Camera transitions 3→2→1→0 from exactly three valid impacts.
- [ ] A-014 Camera damage does not impair detection before destruction.
- [ ] A-015 Destruction removes only the destroyed Camera field, persists for the run, and restores on restart.
- [ ] A-016 Each destruction applies one +150 Tamper Spike (D-086) and no loot or area effect.
- [ ] A-017 Automatic targeting and Ricochet follow the exact Camera candidate and tie-break rules.
- [ ] A-018 Captain Camera remains outside the standard Camera destruction system.
- [ ] A-019 Eighth Camera destruction completes Network Blackout exactly once; 0–7 remains partial.
- [ ] A-020 Extraction succeeds at 0/8 or 7/8 Cameras when the required combat graph is complete.
- [ ] A-021 Extraction remains locked at 8/8 Cameras when any required mob, elite/sub-boss, or boss objective is incomplete.
- [ ] A-022 Required combat order is three mob encounters, The Improper Search Daemon, then The Algorithmic Moderate.

## Gate B — Determinism

- [ ] B-001 Three executions of every golden replay produce identical critical events and state digests.
- [ ] B-002 Golden replays pass on every supported architecture and target device. A supported architecture is arm64 on a D-020 device class; macOS hosts and iOS Simulator are development evidence, not substitutes (D-080).
- [ ] B-003 Restart restores the same initial state for the same Replay Identity.
- [ ] B-004 Suspend/resume does not advance authoritative state from wall-clock time.
- [ ] B-005 Unknown replay versions fail with a typed incompatibility result.
- [ ] B-006 Collection order, targeting ties, spawn ties, and terminal ties have tests.
- [ ] B-007 A rules-affecting change cannot alter a golden result without an explicit version change and rationale.
- [ ] B-008 Animation, VFX, audio, haptics, camera, and refresh rate do not mutate authoritative results.
- [ ] B-009 CD-001 through CD-014 pass with identical ordered events and state digests.
- [ ] B-010 Same-tick Camera destruction removes that Camera contact before continuous Exposure and applies Tamper afterward.
- [ ] B-011 Simultaneous hits and multi-Camera destruction resolve by stable entity ID without duplicate Tamper.
- [ ] B-012 CP-001 through CP-010 pass, including RNG-stream isolation and exhaustive layout fairness.
- [ ] B-013 EN-001 through EN-010 pass with exact encounter totals and spawn fairness.
- [ ] B-014 UP-001 through UP-010 pass for protected selection and upgrade isolation.
- [ ] B-015 BO-001 through BO-010 pass for phases, attacks, cancellation, and terminal precedence.
- [ ] B-016 `fixtures/kernel-vectors-001.json` and `replay-smoke-001.json` pass unchanged on every supported architecture (as defined in B-002).
- [ ] B-017 Every accepted runtime asset has one schema-valid provenance record and SHA-256.

## Gate C — Stability and performance

Run three consecutive complete runs on a physical iPhone 12 or approved no-better equivalent.

- [ ] C-001 No crash, soft lock, memory warning, or unbounded growth.
- [ ] C-002 Frame-time p50 ≤ 16.67 ms.
- [ ] C-003 Frame-time p95 ≤ 17.0 ms (60 Hz target with sub-millisecond CADisplayLink timestamp tolerance).
- [ ] C-004 Frame-time p99 ≤ 25 ms.
- [ ] C-005 No gameplay frame exceeds 50 ms.
- [ ] C-006 No sustained presentation interval falls below 55 fps.
- [ ] C-007 No serious or critical thermal state occurs.
- [ ] C-008 Pools remain bounded and contain no stale lifecycle state.
- [ ] C-009 Ten consecutive automated complete-run simulations pass.
- [ ] C-010 Twenty manual restarts across all phases pass.
- [ ] C-011 Atlas, resident-memory, entity, projectile, particle, and transient ceilings match D-021.

## Gate D — Visual assets and animation

- [ ] D-001 Player remains identifiable at peak density and 50% gameplay scale.
- [ ] D-002 Lethal telegraphs and projectiles outrank decoration in every capture.
- [ ] D-003 The five standard-enemy, Improper Search Daemon, and Algorithmic Moderate silhouettes are distinguishable without color.
- [ ] D-004 Sprite contact points remain stable across clips.
- [ ] D-005 Camera fields and attack cones remain distinguishable.
- [ ] D-006 Every damaging animation provides its required anticipation.
- [ ] D-007 Animation commit markers align with authoritative event ticks.
- [ ] D-008 Reduced Motion preserves timing, meaning, and difficulty.
- [ ] D-009 No uncontrolled full-screen flash or unbounded emitter exists.
- [ ] D-010 Every shipped asset passes provenance, manifest, atlas, dimension, color-space, alpha, content, and reachability checks.
- [ ] D-011 No source master, rejected asset, other-city asset, or unreachable asset ships.
- [ ] D-012 Visual review plates pass on light, dark, grayscale, color-vision, dense-combat, and reduced-presentation variants.
- [ ] D-013 The Civic Seam is recognizable through grid, architecture, transit, repair, and surveillance language without labels.
- [ ] D-014 P0 inventory is complete before P1/P2 polish is admitted.
- [ ] D-015 No exact seal, real logo, copied street art, film/game asset, tourist collage, arbitrary cable car, or full-neon skin ships.
- [ ] D-016 Fog and ambient motion never conceal or outrank required gameplay information.
- [ ] D-017 Each landmark supports navigation, threat, cover, or progression.
- [ ] D-018 Operational, Damaged, Critical, and Destroyed Camera states are distinguishable without color or rapid blinking.
- [ ] D-019 Camera field presentation clears on the authoritative destruction update.
- [ ] D-020 Impact/destruction VFX remain bounded and reduced presentation preserves all state information.
- [ ] D-021 No Camera idle, hit, or ambient animation translates or rotates its authoritative housing or field.
- [ ] D-022 The user-selected street-corner look and intermediate elevated view resolve to one consistent projection across Player, Camera, representative solid, upright prop and ground at native and 50% gameplay scale. Four player facings show distinct body orientation with visible upper surfaces; east/west do not become eye-level profiles.
- [ ] D-023 Applicable locomotion clips have 16 distinct chronological frames per authored facing for the Player (`player_move`) and 8–12 distinct frames per authored facing for enemies (8 frames shipped in `clip-metadata-002` per D-131/D-132/D-137), with stable ground contact, coherent equipment/anatomy, clean loop seam and unchanged authoritative timing. Stationary and attack-only states follow their actual clip contracts.
- [ ] D-024 Every standard Camera displays exactly one complete municipal device frame at a stable mount. Seeded logical `housingFamily` identity, placement/fairness results and replay digest remain unchanged. Captain emitters are visibly boss-owned and never imply standard three-hit Integrity.

## Gate E — Arena design and fairness

- [ ] E-001 All seven zones are reachable and preserve minimum path widths.
- [ ] E-002 No false wall, false opening, unexplained invisible boundary, or collision trap remains.
- [ ] E-003 The first Camera is seen before it can detect the Player.
- [ ] E-004 The Player escapes one isolated observation event before combined combat pressure.
- [ ] E-005 Civic Plaza and Lockdown retain at least one readable circulation loop.
- [ ] E-006 Pressure Route provides stealth-favored and combat-favored paths that reconnect.
- [ ] E-007 Every hostile spawn satisfies region, geometry, viewport, distance, reachability, and telegraph rules.
- [ ] E-008 When no valid spawn exists, spawning delays or skips without weakening constraints.
- [ ] E-009 Every upgrade retains viable Captain positioning.
- [ ] E-010 Extraction uses only previously taught pressure systems.
- [ ] E-011 Competent segment and complete-run pacing falls within the arena targets.
- [ ] E-012 Debug overlays and heatmaps show no invalid geometry, unreachable area, or spawn leak.
- [ ] E-013 The diagonal transit spine remains readable from at least four major landmarks.
- [ ] E-014 All seven zones are distinguishable by massing and material language.
- [ ] E-015 Apparent grade, stairs, and pitched vehicles do not create false movement or ballistic expectations.
- [ ] E-016 Phoenix Steps are visually unique and readable as the final destination.
- [ ] E-017 AR-001 through AR-010 pass against the canonical arena manifest.
- [ ] E-018 Manifest contains exactly 7 zones, 14 permanent solids, 5 gates, and 18 valid Camera sockets.
- [ ] E-019 Extraction requires 300 consecutive in-zone ticks and resets immediately on exit.
- [ ] E-020 Every coordinate, socket, trigger, and solid is in bounds and schema-valid.
- [ ] E-021 The shared reference scene and each repaired solid/prop show contact/base/footprint agreement during traversal; no alpha padding, wall art or upright-prop scale creates a false opening or invisible blocked region.

## Gate F — Accessibility and comprehension

- [ ] F-001 New players learn movement without external explanation.
- [ ] F-002 New players identify Camera fields and explain how to reduce Exposure.
- [ ] F-003 Players understand why Lockdown began.
- [ ] F-004 Players attribute each recorded death to an observable cause.
- [ ] F-005 Color is not the sole carrier of Detection State, damage, objective, or telegraph class.
- [ ] F-006 Critical non-text state contrast reaches 3:1 and normal text reaches 4.5:1.
- [ ] F-007 Menus, upgrades, pause, and results work with VoiceOver.
- [ ] F-008 Dynamic Type up to 200% reflows or scrolls without loss of function.
- [ ] F-009 Touch targets are at least 44 × 44 points.
- [ ] F-010 Both handedness modes pass on the SE-class screen.
- [ ] F-011 Reduced Flash, Reduced Motion, captions, HUD scale, and separate audio/haptic controls pass.
- [ ] F-012 Every upgrade defeats the Captain without undocumented exploits.
- [ ] F-013 First Camera encounter communicates `3 HITS` and `DESTRUCTION ADDS EXPOSURE` visually, through captions, and through VoiceOver.
- [ ] F-014 Integrity notches and `+150 TAMPER` remain readable on the SE-class screen.
- [ ] F-015 UI-001 through UI-008 pass on every device class and handedness mode.
- [ ] F-016 AH-001 through AH-006 pass with audio/haptics both enabled and disabled.
- [ ] F-017 ER-001 through ER-008 pass, including canonical JSON and UInt64 ID round-trip.
- [ ] F-018 RC-001 through RC-008 in [receipt-contract-migration.md](receipt-contract-migration.md) pass using actual runtime serialization and independent strict v2 schema validation. Retain all existing semantic assertions, golden digests, archive atomicity and retention checks. Archive recognition alone is not certification.

## Gate G — Playtest signal

Test with at least five people who did not implement the feature.

- [ ] G-001 At least four of five complete onboarding without instruction.
- [ ] G-002 At least four of five correctly describe Exposure after one run.
- [ ] G-003 No repeated confusion pattern remains unresolved.
- [ ] G-004 At least three of five voluntarily begin another run.
- [ ] G-005 Median competent successful run duration is 5–8 minutes after onboarding.
- [ ] G-006 Feedback identifies surveillance pressure—not generic combat—as a defining feature.
- [ ] G-007 At least four of five can distinguish each standard-enemy role, Camera field, enemy projectile, and objective without a legend after one run.

## Expansion decision

A second level is authorized only when Gates A–G pass, D-013 and D-021 are settled, and all severity-one and severity-two defects are closed.

Possible decisions:

- `EXPANSION_GATE_PASSED`
- `EXPANSION_GATE_FAILED`
- `EXPANSION_GATE_NOT_COMPUTABLE`

Failure does not authorize undocumented exceptions. Correct the slice, update the specification through governance, or record why evidence is insufficient.

## Stage A — Emulated pre-release qualification (D-128)

Before physical `D-020` hardware and five external human playtesters execute Stage B (`EXPANSION_GATE_PASSED` above), a candidate build is evaluated for **Stage A pre-release / TestFlight qualification**:

- `STAGE_A_QUALIFIED`
- `STAGE_A_FAILED`
- `STAGE_A_PENDING`

| ID | Stage A requirement | Boundary vs Stage B |
|---|---|---|
| `SA-001` | All automated functional, determinism, arena, accessibility, shipping-bundle (`0` duplicate/orphaned `RuntimeAssets` PNGs in `Release`), and `run-receipt-002` (`F-018`) checks pass. | Required for both Stage A and Stage B. |
| `SA-002` | Cross-ISA replay parity passes across `arm64` (macOS + iOS Simulator) and `x86_64` (`linux/amd64` Swift 6 container) on `RM-001` × 3, `kernel-vectors-001`, `complete-run-vectors-001`, and a full piloted encounter-graph run. | Development/pre-release cross-ISA proof; Stage B `B-002` still requires physical `arm64` `D-020` devices (`D-080`). |
| `SA-003` | Four-profile iOS Simulator matrix (`667 × 375` SE 3rd gen, `844 × 390` floor viewport, `852 × 393` Dynamic Island standard, ProMotion-class capped at 60 Hz) passes 3 consecutive complete `GameScene` runs (`-SSQA`), 20-restart soak, foreground/background + audio interruption cycles, SE left/right handedness, and 200% Dynamic Type. | Emulated layout/lifecycle proof; Stage B `C-001`–`C-007`, `D-021`, and `T1050` still require physical iPhone 12 / `D-020` capture. |
| `SA-004` | Scripted `ss-rules-015` bot pacing sweep (`seeds 1–40 × 3 upgrades` across `firstRun`, `competent`, `stealth`, `loud`) verifies legal replay parity and competent winning median inside `5–8` minutes. | Scripted pacing baseline; Stage B `T305` and `G-005` still require human sessions. |
| `SA-005` | Whole-scene visual review plates (`704 × 326` native, `50%` scale, grayscale, deuteranopia; quiet, legal-encounter, and dense legal-encounter with HUD/field-on) are exported from the shipping renderer; `STAGE_A_QUALIFIED` additionally records explicit `ownerVisualReviewApproved` against `street-corner-approved-concept.png`. | Separates technical plate export from owner visual acceptance per `benchmark-production.md#whole-scene-review-contract`. |
| `SA-006` | Zero open severity-one or severity-two defects in `DefectRegistry`. | Required for both Stage A and Stage B (`T906`). |

## D-103 — combat causality

See [combat-causality.md](combat-causality.md) for collision, damage evidence, weapon anchor, upgrade clarity and bounded history. CC-001–CC-007 cover phases 1–2; CC-008 remains phase 3.

T1035 automated coverage must include no-target/no-shot, opposite movement and aim, retired-shot evidence, Jammer inactive/clamped/Tamper cases, Ghost Step expiry and ordinary Dodge, reduced presentation, selection order/activation and input reset. Device VoiceOver and 200% text usability remain unproven until the later physical pass.

## D-104 — visual reference and production gate

### Whole-scene acceptance clarification, 2026-11-16

D-022–D-024 and E-021 remain open until their required evidence passes, including the [whole-scene review contract](benchmark-production.md#whole-scene-review-contract). The original approved `street-corner-approved-concept.png` is the whole-scene visual benchmark. Midpoint selects ground projection only. The approved canonical clarification does not accept current artwork or adopt new numerical visual tolerances.

- Require recorded verdicts for **composition**, **viewpoint and scale**, **materials and palette**, **lighting**, **grounding**, and **HUD/field readability** against the unchanged reference. Unknown or failed dimensions remain open.
- Require ordinary HUD/field-on quiet, legal-encounter and dense legal-encounter evidence at native size, 50% scale and grayscale. Staged art-only views and geometry overlays are secondary. A quiet static fixture is partial evidence, not completion of encounter, moving-contact or animation gates.
- Require exact reference/candidate identities, matched control framing/state/settings, explicit intentional differences and retained rejected evidence. UNREGISTERED sources do not satisfy grounding by borrowing previous anchors or treating guessed hidden corners as measurements.
- Record **technical verification**, **coordinator visual review**, **owner acceptance**, and **production admission** separately. Passing CI or a coordinator recommendation cannot replace owner acceptance or override rejection. Existing source/playback, migration and physical/human gates still control production admission.
- Do not expand rejected or unreviewed first samples into detailed states/clips. Authorized bounded diagnostics may proceed with deficits explicit. Preserve original release5/13 and 0.375s settle as bounded approvals only. Runtime #237 and #238 remain independent defects, not waived by the visual clarification.

These requirements clarify existing BP-001/BP-012 fidelity gates, not new gameplay or blanket art approval. Diagnostic physical-device checks remain permitted under D-105 before art acceptance, with the evidence limits below.

### Existing visual and runtime evidence requirements

See [visual-reference.md](visual-reference.md). D-022–D-024 and E-021 require actual game-scale review plates and runtime evidence; the phase-4 concept images alone do not pass those gates. Preserve B-001/B-007/B-008/B-012 placement/replay results when mapping logical Camera families to one visual family. Produce the complete character and Camera playback review before admitting those families to production.

Physical-device checks of the current build do not wait for that review (intent `2026-10-29-device-feedback-loop`). Frame time (C-003), suspend/resume (B-004, PC-008), input (PC-009), damage attribution (combat-causality.md) and the 2026-10-13 device-QA findings may be re-run on any build. Each device session records the runtime commit and whether it used production or candidate art. A device session on unadmitted art is evidence about feel, performance and correctness only; it does not pass D-022–D-024 or E-021.

[BP-001–BP-006](benchmark-production.md) define the evidence recipe for those gates. D-022 requires the actual 704×326 renderer with HUD and quiet/dense encounter samples, not a flattened concept background. D-023 requires the exact clip-scope/cadence matrix, source pose review and normal/slow/frame-step playback. D-024 requires 3→2→1→0 settled states, interruption and Reduced Motion, with no duplicate field-off housing. E-021 requires authoritative overlay plus front/rear/corner traversal and projectile contact. Record exact build, asset hashes, viewport/display scale and settings. Keep each gate open until both automated invariants and visual evidence pass.

**OBSERVED: bounded owner selection, 2026-11-16 01:39:04 UTC.** BP-001 midpoint visual basis is selected following the 72-plate reference-ground-fit trial. The dated [D-108 clarification](decisions.md#d-108-clarification-bp-001-midpoint-selected-2026-11-16) pins runtime `c1f9fb5106759ec19da9d8d82fc542de9846b394` and both comparison indexes with native/half/grayscale quiet and legal-encounter captures. This satisfies the projection-choice source-detail prerequisite only. It does not accept numerical source elevation, final zoom, production art, full D-022/D-023/D-024/E-021 gates, physical/human QA, merge or receipt adoption. Original concept benchmark and 0.375s settle remain unchanged; runtime #237 stays open without weakening its assertion.

BP-005/BP-007 building admission requires separate labeled wall-contact and walkable-apron geometry in the source master, registered to runtime world geometry. An alpha silhouette or roof-derived hidden corner is insufficient. The current [building sample](../../docs/review/building-registration/review.md) remains FAILED_REGISTRATION_NOT_ADMITTED.

BP-009: occluded Player ground position and solid boundary remain understandable without false roof elevation or invisible actors. Require continuous transitions, Reduced Motion and legal hazard/encounter evidence; static endpoint comparisons alone do not pass.

BP-003 v2 admission requires the structural target schema plus runtime semantic validation, exact mechanical-conversion parity and the playback checks in animation-timing-migration.md. Schema validation alone is insufficient; active v1 remains until the coordinated migration passes.

BP-003 one-shot gate: selected event-facing controls both texture frames and exact lifetime; turning does not restart it, a new qualifying event does, and late visibility does not extend it. Fallback retains live facing. Require the event-facing/phase test matrix and native-scale readability comparison in animation-timing-migration.md before active v2 admission.

BP-002/BP-008 controlled-source evidence must distinguish rig/solver correctness from art and world-travel acceptance. Require the editable costume master, four coherent facings and native renderer comparison in [controlled-character-source.md](controlled-character-source.md); a skeleton-only proof cannot close D-023.

BP-007 high-resolution outline acceptance requires equal-framing captures and mask/placement tests using equivalent 64×64, 256×256 and 384×384 sources at the same logical actor canvas. Preserve the specified Player stroke and enemy dash treatment, including asymmetric transparent margins and noncentral anchors. Show an actual texture change through normal post-action refresh and Reduced Motion, with no previous-frame outline left behind; invalid/unsupported sources must clear stale output. Record source limits, mask/output sizes, peak scratch allocation, retained mask bytes, cache-key distinctions and bounded churn. Reject missing outlines, source-density-dependent thinning, clipped padding and displaced anchors. Native/zoom visual review and later device memory/frame-time evidence remain required; a higher input-size cap alone does not pass.

BP-010 painted-character acceptance requires the controlled treatment comparison and full backdrop/motion/combat/readability matrix. Reject constant cues that imply a transient gameplay state, loss of non-colour faction identity, ungrounded placement or changes to attack/field truth. A static no-outline portrait cannot pass. Production contract and runtime must name the same selected treatment; until then, review-only suppression is permitted solely in the benchmark fixture and normal play retains D-094.

BP-002 layered-source admission also requires the setup-pose and joint-range evidence in controlled-character-source.md: independent part ownership, retained costume proportions, authored overlaps and editable controls. Pixel-exact reconstruction or fitted landmarks alone cannot close the source gate. Require explicit measurement spaces, reviewed depth treatment and authored foot-contact landmarks before accepting projected gait or contact claims.

BP-008 displayed-contact acceptance requires actual post-action frame identity and authoritative/rendered position records with video, following benchmark-production.md. Reject a claim based only on a continuous source solver, expected tick-derived frame index, or static/Reduced Motion composition fixture. The moving harness must demonstrate changing textures and uninterrupted playback across observations. Existing cardinal/diagonal, analog, collision, reversal and interruption cases remain required; no numerical slip tolerance is introduced by this clarification.

D-104 field-readability evidence must include the Camera field contrast comparison in benchmark-production.md. Record the selected treatment and its parameters only after the required geometry/lifecycle and backdrop/encounter comparisons. The current pale-ground grayscale failure remains open; isolated device texture tests and quiet composition captures cannot establish field readability or overall benchmark acceptance.

BP-001 street-surface evidence must distinguish the placed composition from the legal arena. Reject tiled curbs/rails, stretched edge tiles, infrastructure through solids, or presentation details that change simulation. Require plain/furnished native and grayscale comparisons with the registered building, actor/field cues and unchanged digest; this does not replace live traversal and encounter acceptance.

T1045 / BP-008 evidence revisions: a source-volume candidate cannot inherit prior-asset visual acceptance. Require source/export identity, preserved pose/registration evidence, separate normal/quarter-speed visual review, and fresh real-renderer coverage/contact/motion-mode results. Distinguish loading duration, callback timing and physical presentation. A repeated all-frame result closes only its named capture scope; shared scene, other facings, interactions, production admission and device gates stay open.

BP-007/BP-009 repair evidence must show Camera-post ground ordering and opacity restoration, filled inverse-view exterior with the original arena boundary still legible, and unchanged state digests. Moving review at both speeds precedes device testing; sampled captures do not establish full action playback or release acceptance.


BP-008 transition acceptance clarification (2026-10-19): require untrimmed initial idle → movement → settled idle evidence, with explicit absent-sprite/texture records and both motion modes, in addition to all-frame loop coverage. Exercise release from every observed movement phase, restart, reversal and existing action interruptions. Review normal and quarter speed separately. The six 2026-10-16 movement traces ending at tick 75 do not satisfy this gate despite their passing movement assertions. See benchmark-production.md, “Player idle and locomotion transition evidence.”

BP-008 recorded-pose evidence clarification (2026-10-19): distinguish authored pose count, renderer-observed pose indices and exported video frame count. Retiming a normal-speed capture to quarter speed preserves its omissions; it does not supply missing contact poses. Retain normal-speed evidence for cadence and actual delivery. Supplement incomplete contact evidence with a separately labeled native frame-step/all-pose inspection using the same backed textures and registration. Do not call that diagnostic proof of normal-speed delivery, change world travel, or stretch the production clip to force coverage. Record omitted indices and keep the contact gate open until they are inspected. This applies the existing normal/slow/frame-step requirement rather than selecting a new artistic duration.
