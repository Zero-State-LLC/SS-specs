# Technical Plan: San Francisco Vertical Slice

## Current handoff, 2026-11-16

Apply the [whole-scene review contract](benchmark-production.md#whole-scene-review-contract) and [D-104 clarification](decisions.md#d-104-clarification-whole-scene-benchmark-2026-11-16). The original approved concept is the benchmark, midpoint is ground projection only, and current artwork remains unaccepted. Complete bounded whole-scene diagnostics and explicit deficit review before detailed expansion of rejected samples. Keep technical verification, coordinator visual review, owner acceptance and production admission separate. No new numerical tolerance, production migration or merge authorization. D-105 diagnostic device checks remain allowed before art acceptance.

## Historical handoff, 2026-10-25

Aaron continues from the [continuation brief](../../docs/review/aaron-continuation-2026-10-25.md). Stop recorder/OBS troubleshooting; retain the0.375-second Player candidate and bounded visual approval. Prioritize remaining Player releases/facings/actions, then shared-scene integration and direct iPhone validation. Live cadence/performance remain unverified and required before production admission; they do not block further source work. Historical recorder-dependent next-step notes below are superseded for sequencing only. No parent production task is Done.


Status: BASELINE  
Depends on: `spec.md`, constitution 1.2.0

## 1. Platform baseline

```yaml
platform: iPhone
orientation: landscape-left-and-right
minimum_os: iOS 18.0
language: Swift 6
renderer: SpriteKit
application_shell: SwiftUI
simulation_step: 60Hz
presentation_target: 60fps
networking: none
accounts: none
persistence: settings-and-local-run-receipts
```

The runtime repository is `scrimshawlife-ctrl/SS-runtime`.

## 2. Runtime boundary

SpriteKit owns presentation, input sampling, audio, and animation. A platform-independent deterministic simulation module owns authoritative gameplay. SwiftUI owns application lifecycle, menus, settings, protected overlays, and accessible non-gameplay controls.

## 3. Module model

| Module | Responsibility | Prohibited ownership |
|---|---|---|
| SimulationClock | Fixed-step tick progression | Wall-clock gameplay authority |
| WorldState | Canonical entities and run state | Render nodes |
| InputBuffer | Ordered normalized commands | Device-specific event objects |
| MovementSystem | Movement and collision resolution | Animation decisions |
| DetectionSystem | LOS, Camera contacts, Exposure, Detection State | Cone rendering |
| CombatSystem | Target selection, attacks, damage, death | Particle effects |
| EnemySystem | Spawn eligibility and enemy behavior decisions | Scene graph queries |
| ExposureDirector | Escalation schedule and Lockdown latch | Audio cues |
| ObjectiveSystem | Captain and Extraction prerequisites | UI navigation |
| ResultBuilder | Immutable run result | Persistence policy |
| ArenaLoader | Validated arena data | Sprite bounds as collision |
| VisualCatalog | Asset IDs, atlases, clips, provenance receipts | Gameplay rules |
| AnimationProjector | Authoritative event-to-clip projection | Rule mutation |
| Renderer | Projection of authoritative state | Rule mutation |

## 4. Determinism

- Use a fixed 60 Hz simulation step.
- Use an injected seeded random generator.
- Do not iterate unordered collections when order affects results.
- Give every authoritative entity a stable identifier.
- Define tie-breakers for targeting, spawning, collision, damage, and simultaneous terminal events.
- Quantize or otherwise control floating-point behavior where cross-device equivalence requires it.
- Record normalized input commands by tick.
- Compute a final authoritative state digest for test comparison.
- Keep camera, animation, VFX, audio, haptics, and display refresh outside gameplay authority.

Replay envelope:

```text
rulesetVersion
levelVersion
seed
inputSchemaVersion
ordered { tick, command }[]
```

A replay with an unknown version MUST be rejected with a typed incompatibility result.

## 5. Simulation state

Minimum authoritative state:

- tick and run phase;
- Player position, velocity intent, health, cooldowns, and upgrade;
- entity registry with stable IDs;
- Camera definitions and active status;
- current Exposure and Detection State;
- Lockdown latch;
- Captain state;
- Extraction lock and countdown;
- seeded generator state;
- terminal result, if any.

## 6. Versioned data contracts

Versioned data defines:

- Arena geometry, zones, navigation, and spawn regions
- Camera transforms, fields of view, range, and occlusion masks
- Exposure thresholds, rates, grace periods, and recovery
- Enemy attributes and escalation eligibility
- Weapon and upgrade parameters
- Captain phases, telegraphs, and attack vocabulary
- Extraction duration
- Visual asset records, atlases, anchors, and provenance
- Animation clips and authoritative event markers
- Performance budgets

Data loading MUST validate invariants and fail before starting a run when configuration is invalid.

## 7. Visual and arena contracts

The following artifacts are normative:

- `visual-assets.md`: art direction, inventory, palette roles, VFX, HUD, atlases, and validation
- `animation.md`: state machines, clip metadata, telegraphs, event alignment, and reduced motion
- `arena.md`: arena intent, seven-zone topology, pacing, navigation, surveillance, and spawn fairness
- `arena-layout.md`: exact coordinate semantics, geometry, gates, sockets, Extraction timing, viewport, and vectors
- `contracts/civic-seam-arena-005.json`: executable Level 1 geometry and socket source
- `contracts/civic-seam-arena-005.schema.json`: structural arena-manifest validation
- `camera-destruction.md`: per-run fixed Camera behavior, Integrity, targeting, optional Network Blackout, Tamper Exposure, tick order, presentation, receipts, and golden vectors
- `camera-placement.md`: seeded authored-socket selection, zone quotas, fairness invariants, RNG isolation, schema, receipts, and golden vectors
- `encounter-objectives.md`: canonical mob, elite/sub-boss, boss, and Extraction objective graph
- `enemies-and-encounters.md`: exact standard-enemy state machines, statistics, wave tables, spawning, completion, and vectors
- `bosses.md`: Improper Search Daemon and Algorithmic Moderate phases, attacks, timing, defeat, and vectors
- `upgrades.md`: protected one-of-three selection and exact Signal Jammer, Ricochet Pulse, and Ghost Step effects
- `contracts/combat-content-010.json`: machine-readable combat tuning source
- `hud-tutorial.md`: reference layout, handedness, tutorial state machine, copy, and accessibility
- `audio-haptics.md`: event projection, priorities, coalescence, music states, and captions
- `events-receipts-replays.md`: event ordering, receipt persistence, replay validation, and results
- `contracts/event-001.schema.json` and `event-catalog-001.json`: authoritative event envelope and payload catalog
- `contracts/run-receipt-002.schema.json`: strict terminal receipt envelope; historical v1 remains immutable
- `receipt-contract-migration.md`: RC-001–RC-008, v2-only writer and non-certifying archive identity classification
- `contracts/asset-record-001.schema.json`: fail-closed provenance and runtime asset intake record
- `fixtures/kernel-vectors-001.json` and `fixtures/replay-smoke-001.json`: initial implementation fixtures
- `completeness-audit.md`: runtime creation gate and evidence boundary
- `contracts/presentation-assets-004.json`: required runtime-facing HUD, telegraph, objective, and audio IDs
- `visual-production.md`: blockout-first workflow, provenance, intake, review plates, and budgets

Receipt migration implementation order is T1061: bundle and parity, serializer, archive identity classification, independent actual-output validation, then unchanged golden and persistence checks. Swift needs no general schema engine. Reuse existing validation and runtime CI. Apply contributor Workflows from AGENTS.md: FM-AS-01–FM-AS-07 for bounded testable changes, FM-PS-04 and FM-PS-06 for fail-closed authority, and FM-DOC-01 for explicit contracts. Runtime evidence is verified under T1061 (RC-001–RC-008), never inferred from schema validity alone.

Final art begins only after grayscale blockout, collision truth, Camera truth, and dense-frame readability pass.

## 8. Test strategy

### Unit and contract tests

- Seeded generator sequences
- Fixed-step advancement
- Collision, reachability, and occlusion
- Exposure accumulation, recovery, thresholds, and latch
- Target and spawn tie-breaking
- Damage and terminal precedence
- Projectile lifecycle reset
- Extraction reset rule
- Arena-schema invariants
- Asset manifest, atlas, frame, anchor, and provenance invariants
- Camera Integrity, target priority, simultaneous-hit, Tamper, dormant-state, restart, and Ricochet vectors
- Animation event-marker alignment

### Golden vectors

Commit canonical fixtures containing Replay Identity, ordered inputs, expected result, expected critical events, and final state digest. Golden changes require an explained ruleset or level-version change.

### Integration

- Complete successful run
- Player death in each encounter phase
- Restart from every phase
- Suspend/resume
- All upgrade paths
- Captain defeat and Extraction
- Invalid replay version
- Small-screen and both handedness layouts
- Reduced Motion and Differentiate Without Color

### Presentation contract

Automated or recorded checks compare:

- visible Camera regions with authoritative geometry;
- telegraphs with authoritative affected areas and commit ticks;
- sprite contact points with authoritative transforms;
- HUD and objective cues with state events;
- reduced presentation with mechanical equivalence.

## 9. Performance

Measure on physical iPhone 12 during three consecutive complete runs.

| Metric | Threshold |
|---|---:|
| Frame-time p50 | ≤ 16.67 ms |
| Frame-time p95 | ≤ 17.0 ms |
| Frame-time p99 | ≤ 25 ms |
| Worst gameplay frame | ≤ 50 ms |
| Sustained presentation | no sustained interval below 55 fps |
| Memory warnings | 0 |
| Serious/critical thermal state | 0 |
| Unbounded entity or transient growth | 0 |

Application/loading transitions are reported separately. Profiled blockout evidence sets exact entity, projectile, particle, atlas-memory, and resident-memory ceilings in D-021.

Textures used together are grouped into bounded atlases and preloaded before their encounter. Offscreen cosmetic animation may reduce frequency. Particle and transient-node counts remain bounded.

## 10. Device matrix

Physical acceptance classes:

1. iPhone SE, 3rd generation — small-screen layout
2. iPhone 12 — performance floor
3. current standard iPhone — primary acceptance
4. current iPhone Pro — high-refresh behavior

Equivalent devices require a recorded equivalence rationale. Routine CI uses SE-class and current-standard simulators. Physical devices remain mandatory for performance, thermal, audio, haptics, and touch acceptance.

## 11. Legacy migration procedure

1. Resolve and tag the exact legacy `main` head as `legacy-multicity-2026-08-24`.
2. Stop active legacy development.
3. Inventory each bounded candidate.
4. Identify dependencies and global state.
5. Write or recover behavioral tests.
6. Decide ADMIT, ADAPT, REWRITE, or REJECT.
7. Port only the smallest admitted responsibility.
8. Verify against the new contract.
9. Archive the legacy repository only after every candidate has a disposition.

Recommended migration order: seeded randomness, simulation clock, movement/collision, Camera LOS, projectile pooling, combat, accessibility/settings shell, audio infrastructure, approved SF assets. Campaign authority, other cities, procedural districts, challenges, and generalized city profiles are excluded.

## 12. Delivery slices

1. Specification closure and legacy freeze
2. Deterministic kernel and replay harness
3. Grayscale movement/arena blockout
4. Camera and Exposure blockout
5. Combat and density blockout
6. Visual language and minimum animation set
7. Enemy escalation
8. Upgrades
9. Captain encounter
10. Extraction and results
11. Final SF art, audio, and polish
12. Performance, accessibility, playtest, and release evidence

Each slice remains executable and testable.

## D-102 correction plan

1. Share the real point-space touch routing with integration tests and consume it outside debug-only autopilot code. Exercise the existing app target in Debug and Release through the existing CI workflow.
2. Finalize contact/recovery, Tamper, and eligible named Exposure pulses in one resolver before publishing Detection State and quiet-approach effects. Retain the terminal and forced-Lockdown rules in exposure.md.
3. Advance only the ruleset identity, review and regenerate affected goldens, and update the runtime spec pin plus bundles atomically after the specification commit exists. Run spec validation, core tests, and parity; record simulator evidence separately from physical-device acceptance.

## D-103 — combat causality

See [combat-causality.md](combat-causality.md) for collision, damage evidence, weapon anchor, upgrade clarity and bounded history. CC-001–CC-007 cover phases 1–2; CC-008 remains phase 3.

### T1035 implementation
Project shot origin/direction and actual Jammer reduction as transient presentation evidence, outside authoritative state and replay identity. Read Ghost Step directly from its authoritative inclusive interval. Reuse stable nodes for aim and upgrade contours; reduced settings use static shapes. SwiftUI owns protected choice buttons and scrolling, through a single validated scene choice boundary that clears held input. Add core evidence and app renderer/selection tests; preserve golden digests.

## D-104 — visual coherence and production sequence

Implement [BP-001–BP-006](benchmark-production.md) in order. Begin by adopting the exact D-104 spec pin and recording existing runtime gaps; this does not admit old art as conforming. The production sample uses real runtime rendering and geometry, with separate source resolution, logical draw size and display-scale records. Preserve each named movement cycle when moving to 16 frames; the elite's 3/7-second cycle cannot be preserved by rounding to integer fps. Resolve presentation timing representation before that asset family migrates. Review Informant pursuit playback explicitly. Camera responses must settle into the newest Integrity state, including interruption and Reduced Motion.

1. Keep the original approved street-corner benchmark and recorded midpoint ground transform distinct. Apply the whole-scene review contract in an isolated real-renderer comparison before multiplying art. Review composition, four-player-facing identity, materials/palette, lighting, apparent scale, building/prop grounding, Camera mount, ordinary HUD/field readability and authoritative footprint overlays.
2. Reconcile visual contracts: 16 distinct frames for each Player locomotion facing (`player_move`) and 8–12 distinct frames for each enemy locomotion facing (per `clip-metadata-002` and D-137); one municipal complete-device presentation for all seeded standard Camera families; Captain retains boss-owned mechanical distinction and a non-color visible marker. Preserve placement RNG/receipt and authoritative replay identity.
3. Revise clip metadata, frame IDs, catalog, manifest and provenance together as each complete production asset family is admitted. Existing six-frame records and five delivered housings remain historical baseline until that migration. Reject partial aligned-sheet claims and unreachable replacement art.
4. D-108 breadth-first order governs continuation behind the whole-scene fidelity gate: Player four facings, municipal Camera, existing enemy roles, then environment. Recheck shared composition as families change. Rejected first samples do not authorize detailed states/clips. After fidelity review, municipal Camera work must finish state clips, remove housing-plus-head composition and verify one device per entity, stable anchor, persistent Integrity states and immediate field-off. Enemy first samples need not wait for every Player action, but still require their authorized scope and review.
5. Validate exact candidate through spec validator, byte parity where bundles change, core and Debug/Release app checks. Keep visual/physical acceptance open until review plates, device measures and human evidence exist.

BP-005/BP-007 building repair: use the [registration investigation](../../docs/review/building-registration/review.md) before changing placement. Obtain explicit ground-plan landmarks and separate walkable apron from wall art. Compare consistent projection alternatives through the shared renderer; keep arena geometry unchanged until an explicitly versioned gameplay decision.

BP-009: compare depth and opacity treatments with projected ground cues before selecting the runtime occlusion policy. Keep solver authority untouched; then validate an eligibility classifier and clear/restore lifecycle.

BP-003 timing migration: use the versioned clip-metadata-002 target schema and in-memory mechanical conversion checker first. Keep active v1 until strict decoding, frame/duration pairing, exporters, resource/version/parity migration and playback gates pass together.

BP-003 one-shot integration: carry event-facing and start tick separately from live facing through tracker, snapshot and renderer. Select the same facing for lifetime and texture sequence; distinguish repeated events from repeated renders, and enter late-visible responses at elapsed phase. Preserve live-facing fallback and existing cancellation/defeat precedence. Validate normal and Reduced Motion before migrating active clips.

T1045 source-production next step: run the [controlled character source pilot](controlled-character-source.md), starting with editable anatomy/foot-target measurements, then benchmark costume and four-facing renders. Keep runtime on reviewed raster delivery; no skeletal runtime migration is proposed.

T1044 / BP-007 outline admission prerequisite (#124): separate source pixel dimensions, logical actor canvas and padded outline mask dimensions. Compare bounded logical-mask generation with density-aware source masks at equal framing; retain the approach that preserves thin silhouettes and the existing faction stroke/dash treatment. Key cached results by all silhouette-affecting inputs (including mask geometry and faction), keep source identities alive only while their keys require them, and bound retained masks. Preserve actor anchor/position while padding the outline. Clear stale outlines on unsupported sources and test the normal post-action refresh after texture replacement. Measure cache churn and temporary/retained bytes before setting production limits; do not claim device performance from simulator captures.

T1042 / BP-010: add isolated DEBUG comparison controls for Player outline opacity/removal while preserving the existing ground shadow, enemy treatment and normal-render defaults. Capture equal-state controls, then the backdrop/motion/combat matrix. Separate source repainting from runtime compositing; record the chosen treatment before changing production readability policy. BP-007 mask/cache profiling remains required for candidates using outlines.

T1045 layered alternative: refine part ownership, author hidden overlaps and review the setup pose and joint range under controlled-character-source.md before the south movement cycle. Exact neutral reconstruction alone is insufficient. Before cycle in-betweening, follow the elevated-motion depth/contact prerequisite and distinguish projected lengths from source/anatomical lengths.

BP-008 displayed-playback evidence: extend the moving benchmark separately from the static composition fixture. Install candidate art once, retain the ordinary texture-duration/action path across observations, and record actual displayed frame identity after actions alongside authoritative and rendered positions. Follow benchmark-production.md's source/export/display distinction; include changing-texture sanity evidence and reversal/interruption phase behavior before choosing a playback policy.

BP-001/BP-010 Camera field contrast follow-through: use the researched comparison in benchmark-production.md. Reuse the existing solid-clipped path for control, dark contour and paired contour; validate removal/reset/clipping and normal/Reduced Motion, then compare the required backdrops and legal/dense encounters before selecting production parameters. No simulation or new-setting work is implied.

BP-001 street-surface follow-through: use the researched shared-sample surface clarification in benchmark-production.md. Keep review patches/details editable and separate from arena data; preserve texture density through cropped edge tiles and apply the same projection as fields. Compare the existing plain fixture before legal-encounter integration.

## D-134 execution order: 2026-11-30

Publish the accepted [readability reconciliation](readability-reconciliation.md) before runtime adoption. Then run independent vertical slices: (1) exact spec-pin adoption and warning boundary repair under T1058 with unchanged damage/replay checks, (2) fail-closed canonical export environment qualification tooling retaining #291 mismatches, (3) bounded HUD/caption readability repair with native before/after evidence, and (4) authored-scale prop/Player comparison without root inference or art replacement. Reuse existing test seams and existing CI. Apply AGENTS.md Workflows, FM-AS-01–FM-AS-07, FM-PS-04/FM-PS-06 and FM-DOC-01. The first slice is not a prerequisite for the other runtime slices once authority is published. All remain behind independent review and their existing visual/device/merge gates.

## Historical execution order: 2026-11-16

The owner selected the BP-001 midpoint basis at 2026-11-16 01:39:04 UTC; see the [D-108 clarification](decisions.md#d-108-clarification-bp-001-midpoint-selected-2026-11-16) for exact runtime comparison paths. The later overall-scene correction and approved [D-104 clarification](decisions.md#d-104-clarification-whole-scene-benchmark-2026-11-16) control current sequencing: bounded whole-scene and material diagnostics, explicit deficit review against the original concept, then breadth-first family continuation behind the fidelity gate. Shared integration is reviewed throughout, not postponed until after environment delivery. Follow [benchmark production](benchmark-production.md) and [kanban](../../docs/kanban.md). Preserve original release5/13 and 0.375s settle; no recorder work. Runtime implementation is coordinator-owned. Numerical source elevation, final zoom, production admission, merge and receipt adoption are not approved. Diagnostic device sessions remain allowed under D-105, but final physical/human acceptance remains separate. The older evidence and continuation notes below remain historical, not the current production order.

### T1045 evidence continuation — 2026-10-15
Follow BP-008's costume-volume and startup/playback boundaries. Preserve the previous south candidate, export the fuller-leg study with unchanged pose samples, and compare normal/quarter speed. Reconcile only the test asset family first, with exact hashes and source provenance; rerun registration, contact, normal and Reduced Motion coverage before shared composition. Build/preload initial scene resources before measured playback and reuse the rendered snapshot for diagnostic fields. Report preparation and post-action diagnostic costs separately. Run app timing measurements serially, then repeat with recording enabled; core validation is a separate run. These are fixture techniques, not new production startup or animation policies.

Implement the BP-007/BP-009 Camera-post/exterior repair as reusable review presentation: projected-ground depth, restored occlusion opacity/contact cue, inverse-view asphalt coverage and outward curb. Record per-frame evidence and compare both speeds.


### Owner sequencing clarification — 2026-10-16

Finish the Player correctly before beginning enemy production. Keep the enemy pipeline as a deferred T1045 dependency under SS-specs #65; see the [current kanban priority](../../docs/kanban.md#current-priority--player-first-2026-10-16). This changes work order, not cast scope or admission requirements. The accepted Player package should demonstrate editable source, genuine directional/action coverage, registration/export provenance and real-renderer validation before serving as the enemy template. Do not mistake the paused-action Camera-post/exterior review for Player animation evidence.

Next Player evidence must use the actual selected clip and continuously displayed frames, with separate normal/quarter-speed review of contacts and the 16→1 seam. Reuse existing capture and source work before adding another harness. Review the exact candidate revision; retain unresolved facing/action coverage and proposed art parameters explicitly. Device testing still follows the visual checkpoint.


BP-008 transition reconciliation order (2026-10-19): retain missing-sprite and warm-up records in the renderer diagnostic first; verify neutral/source correspondence before adding idle delivery to the isolated library; then capture entry/exit across observed phases and both motion modes. Preserve the existing missing-art policy and simulation timing. Only introduce additional transition animation after direct-switch footage identifies the defect. Current evidence inventory is runtime docs/review/player-material-renderer-review/transition-coverage-audit.json. Enemy production remains deferred.

### D-128 Stage A / Stage B qualification split (2026-11-28)

Pre-device and TestFlight candidates evaluate `SA-001`–`SA-006` in [acceptance.md](acceptance.md) (`STAGE_A_QUALIFIED` / `STAGE_A_FAILED` / `STAGE_A_PENDING`): automated core/receipt/bundle hygiene, `arm64` + `x86_64` Linux Swift 6 cross-ISA replay parity, four-profile iOS Simulator matrix qualification, scripted `ss-rules-015` bot pacing (`seeds 1–40 × 3 upgrades`), shipping-renderer whole-scene visual review plate export (`704 × 326` native, `50%` scale, grayscale, deuteranopia), and zero open severity-1/severity-2 defects. Stage B (`EXPANSION_GATE_PASSED`) continues to require physical `D-020` arm64 devices (`D-080`), physical iPhone 12 `D-021` profiling, and five external human playtesters (`T903`, `T904`, `G-001`–`G-007`).
