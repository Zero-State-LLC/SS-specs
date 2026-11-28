# Open Decisions Primary-Source Research & Recommendations (2026-11-28)

**Repositories & Audited Commits:**
- `SS-specs`: `91631e59e9afa1d053c5a62775ca4adb35286a22` (`SS-specs#117`)
- `SS-runtime`: `61b00aa` (`SS-runtime#265`, pinned to `SS-specs@91631e59e9afa1d053c5a62775ca4adb35286a22`)

---

## 1. Summary of Open Decisions & Recommended Dispositions

| ID | Category | Current Status | Recommended Decision |
|---|---|---|---|
| `PD-001` | Runtime UX / Spec Parity | `UpgradePresentation.swift` & `combat-causality.md:20-21` reflect pre-`D-113`/`D-115` (`upgrades-001`) copy | **Execute Now:** Update `Signal Jammer` (cancels M-A/M-B heat reinforcements) & `Ricochet Pulse` (chains only on enemy kill or Camera hit) in `UpgradePresentation.swift` and `combat-causality.md:20-21`. Zero digest impact. |
| `PD-002` | Shell UX / Spec Hygiene | `run-shell.md` §4, §5, §8.1 (`D-126`) settled Pause `TITLE` without terminal clutter; §7 line 109 has stale `"stays open"` prose | **Keep Narrow per `D-126`:** Do not add `TITLE` to the `460×262` terminal card (`0 pt` horizontal slack on `667×375` SE during 3-button Court failure); delete stale sentence in `run-shell.md:108-109`. |
| `PD-003` | iOS App Packaging | `RuntimeAssets` copies `1,199` PNGs (`29.25 MiB`) into `SSRuntime.app` alongside `Assets.car`, including `7` retired `@1x.png` orphans (`2.04 MiB`) | **Execute Two-Part Cleanup Now:** (1) Delete the `7` `D-126`-retired `@1x.png` orphans from `RuntimeAssets`; (2) strip `RuntimeAssets/*.png` in `project.yml` when `CONFIGURATION == Release && ENABLE_TESTABILITY != YES` (saves `29.25 MiB` in shipping `.ipa`, preserves `.m4a` audio + all tests). |
| `PD-004` | Content Schema Boundary | `210` (`fogAnalyticsCloud` orbit), `240` (`cableCarCorrelator` charge trigger), `288`/`72` (`improperSearchDaemon` dash), `56`/`96`/`14` (query) live in Swift | **Defer & Piggyback:** `ADR-001` already removed multi-file duplication in Swift, and bumping `civic-seam-content-011` hashes into `WorldState.digest()` (20+ file golden churn). Bundle with next gameplay tuning bump. |
| `SYNC-01` | Release Gate Bug | `ReleaseCandidateEvidence.Options` defaults `d013Settled: false` even though Decision `D-013` was ACCEPTED on `2026-09-01` (`decisions.md:109`) | **Execute Before Device QA:** Default `d013Settled: true` (Visual Gate `D-013` remains independently enforced in `GateRegistry.visual`). |
| `SYNC-02` | Receipt Task & Gate Census | `T1061` (`run-receipt-002` / `F-018`) is implemented and CI-tested, but unchecked in `tasks.md:252,327` and unmapped in `GateRegistry.swift` | **Execute Before Device QA:** Link runtime receipt-v2 evidence to close `T1061` in `SS-specs` and map `F-018` + `A-013A` in `GateRegistry.swift`. |
| `SYNC-03` | `D-021` / `T406` Profiler | `PeakDensityProfiler` skips M-A/M-B/M-C/Daemon/Boss waves; `D021Ceilings` omits particle/transient ceilings; `AtlasCatalog` estimates flat `65,536 B/tex` | **Execute Before Device QA:** Add full wave/pilot scenarios to `PeakDensityProfiler`, add particle/transient-node fields to `D021Ceilings`, and compute `estimatedResidentBytes` from actual texture dimensions. |
| `SYNC-04` | Spec / Threshold Drift | `PerformanceThresholds.frameTimeP95Ms` is `17.0 ms` vs `acceptance.md:62` `16.67 ms`; stale `-003`/`-004` refs in `plan.md:138` & `enemies-and-encounters.md:74,126` | **Execute Before Device QA:** Reconcile `C-003` p95 (`17.0 ms` display-link jitter vs `16.67 ms`), remove orphaned `presentation-assets-003.json`, and update stale version strings. |
| `D-020` | Physical Device Matrix | `DECISION_PENDING` (`decisions.md:110`) | **Owner Decision:** Adopt explicit 4-class equivalency table (`SE 3rd/2nd gen`, `iPhone 12 / 12 mini` 4 GB floor, `iPhone 15/16`, `iPhone 15/16 Pro` capped at 60 Hz). |
| `D-021` | iPhone 12 Ceilings | `DECISION_PENDING` (`decisions.md:111`, `T406`, `T606`, `T905`) | **Device Session:** Run 3 consecutive complete runs with `-SSQA` on physical iPhone 12 after `SYNC-01..03`, pull `ReleaseEvidence` JSON, and record measured ceilings + 15% headroom. |
| `T1042`–`T1046` | Whole-Scene Art Gate | `PARTIAL` / `NOT_RUN` (`acceptance.md:176-185`) | **Owner Visual Review:** Export native `704×326`, `50%`, and grayscale contact sheet across quiet + dense encounters against `street-corner-approved-concept.png` for 6-dimension owner sign-off. |
| `G-001`–`G-007` | External Playtest Gate | `NOT_RUN` (`T305`, `T903`, `T904`) | **5-Tester Session:** Run combined 5-participant external session; extend `PlaytestEvidence.gateResults()` (`ExternalEvidence.swift:35-64`) to emit all 7 `G-001`–`G-007` gates. |
| `T105` / `D-077` | Provenance Gate | `STANDING_GATE` (`tasks.md:254`, `decisions.md:79`) | **Owner Sign-Off:** Record ElevenLabs commercial subscription-date evidence for legacy/Hexwire SFX and close `T105` migration ledger. |

---

## 2. Detailed Primary-Source Citations

### 2.1 `PD-001` — Upgrade Card Copy vs `upgrades-003`
- `SS-specs/specs/001-single-level-vertical-slice/upgrades.md:26,30,36,83-85` (`D-113`, `D-115`) and `SS-specs/contracts/combat-content-010.json:391,399`:
  - `signalJammer.heatReinforcementReduction = 2` (reduces M-A/M-B heat spawns from `0..2` to `0`).
  - `ricochetPulse.continuationRequiresEnemyKill = true` (enemy hits chain only when `Integrity` reaches `0`; damageable Camera hits always may).
- `SS-runtime/Sources/SurveillanceCore/Presentation/UpgradePresentation.swift:1,27-52`:
  - Header cites `upgrades-001`; `Signal Jammer` omits heat reinforcement cancellation; `Ricochet Pulse` claims `"A hit can continue..."` and `"One continuation per hit"`.
- `SS-specs/specs/001-single-level-vertical-slice/combat-causality.md:20-21`: Retains pre-`D-113` bullet summaries.
- `SS-runtime/App/UpgradeSelectionView.swift:30-55`: Uses 1 column whenever `accessibility || width < 760` (giving `583 pt` inner width on `667×375` SE 3rd gen) inside a `ScrollView` with `.fixedSize(horizontal: false, vertical: true)`.

### 2.2 `PD-002` — Terminal Card Controls & SE `667×375` Geometry
- `SS-specs/specs/001-single-level-vertical-slice/run-shell.md:52-53,90,180-193`: `D-126` resolved §8.1 via `PauseOverlayView` (`RESUME`, `RESTART`, `SETTINGS`, `TITLE`) *"without adding clutter to the terminal card"*. Stale leftover at `run-shell.md:108-109`.
- `SS-runtime/Sources/SurveillanceCore/Presentation/HUDLayout.swift:206-303` & `App/HUDRenderer.swift:899-925`:
  - Panel width `460 pt`: `20 + 98 (REHEARSE COURT) + 12 + 200 (centered RESTART) + 12 + 98 (SHARE) + 20 = 460 pt` (`0 pt` slack; adding a 4th button reduces two side buttons on one side to `43 pt < 44 pt`, violating `F-009` / `RS-006`).
  - Panel height `262 pt`: Row 6 bottom `panel.y + 178` vs `restart.y = panel.y + 190` (`12 pt` vertical clearance, asserted by `DailyRunGhostTests.swift:518-530`).

### 2.3 `PD-003` — `RuntimeAssets` vs `Assets.xcassets` Inventory
- `Sources/SurveillanceCore/Resources/RuntimeAssets/`: `1,237` files (`41,602,582` B = `39.68 MiB`):
  - `38` `.m4a` files (`10,932,949` B = `10.43 MiB`) — loaded by `App/AudioEngine.swift:319,429,443`.
  - `1,192` catalog-backed `.png` files (`28,531,696` B = `27.21 MiB`) — 100% SHA-256 identical to `App/Assets.xcassets/*.spriteatlas`.
  - `7` retired `@1x.png` orphans (`2,137,937` B = `2.04 MiB`): `env_camera_{municipal_dome,ornamental_civic,storefront,temporary_mast,traffic_reader}@1x.png`, `env_motif_{counter_signal,repair}@1x.png` — retired in `D-126` (`asset-catalog-001.json:23507-23776` `admissionDecision: "excluded"`, `runtimePath: null`).
- `App/WorldRenderer.swift:1540-1542` + `visual-language-002.json:24`: `is25DProjected == true` and `runtimeOutlineReadback == false` cause `syncOutlines()` to return before evaluating `sprites.untrimmedSourceImage(for:)` in shipping builds.
- Test callers requiring `RuntimeAssets/*.png`: `OriginalArtTests.swift:43-52`, `LegacyAdmissionTests.swift:152-165`, `AppTests/CopiedDirectionBytesTests.swift:34`, and `AppTests/DisplayedPlaybackTests.swift:365,942,1171` (run with `ENABLE_TESTABILITY=YES` in `.github/workflows/ci.yml:99-104`).

### 2.4 `PD-004` — Remaining Hardcoded Combat Constants & Digest Coupling
- `cableCarCorrelator.charge.speed = 300` is already in `combat-content-010.json:32`.
- Remaining Swift constants matching canonical prose: `EnemySystem.swift:200` (`210`), `EnemySystem.swift:233` (`240`), `CombatContent.swift:262-263` (`288`, `72`), `EnemyTypes.swift:86-88` (`56`, `96`, `14`), `EnemySystem.swift:19` (`8`), `CornerPursuit.swift:9-14` (`4`, `8`, `2`), `SpawnFairness.swift:4-5` (`30`, `300`).
- `Sources/SurveillanceCore/World/WorldState.swift:94-100`: `StateDigest.canonical` hashes `state.identity.contentVersion`, coupling any `civic-seam-content-011` bump to all golden replay/vector SHA-256 digests across both repositories.

### 2.5 `SYNC-01..04`, `D-020`, `D-021`, `T1042`–`T1046`, and `G-001`–`G-007`
- `decisions.md:109-113`: `D-013` is `ACCEPTED`; `D-020` and `D-021` are the sole `DECISION_PENDING` rows.
- `ReleaseCandidateEvidence.swift:97`, `ExpansionGateDecision.swift:58`, `ReleaseEvidenceStore.swift:31,56`: `d013Settled` defaults to `false`.
- `PeakDensityProfiler.swift:83-116`, `D021Ceilings.swift:8-20`, `App/SpriteLibrary.swift:208-210`: `PeakDensityProfiler` fast-forwards past combat encounters; `D021Ceilings` lacks particle/transient-node ceilings; `AtlasCatalog` uses flat `256×256` byte heuristic.
- `PerformanceThresholds.swift:4-6` vs `acceptance.md:62` & `plan.md:195`: `17.0 ms` vs `16.67 ms` p95 threshold.
- `ExternalEvidence.swift:35-64`: `PlaytestEvidence.gateResults()` currently emits `G-001`, `G-002`, and `G-004`, omitting `G-003`, `G-005`, `G-006`, and `G-007`.
