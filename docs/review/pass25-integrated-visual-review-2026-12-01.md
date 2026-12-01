# Pass 2.5 & Integrated Whole-Game Visual Review (2026-12-01)

**Decisions:** `D-135` (OD-1..OD-6), `D-136` (Pass 2.5 Actor Polish & Integrated HUD Adoption)  
**Audited Runtime Head:** `Zero-State-LLC/SS-runtime#301` @ `deaaabc60353d0db78059c3f68183c55d8f2543b`  
**Audited CI Run:** `https://github.com/Zero-State-LLC/SS-runtime/actions/runs/46667404603` (**5/5 GREEN**: `spec-parity` `3m3s`, `device-sitting` `6m8s`, `swift` `14m58s`, `app (Release)` `19m40s`, `app (Debug)` `53m49s`)  
**Golden Replay Digest (`seed=1`, `ricochetPulse`, 17,559 ticks, `success`):** `2898e8d24d5594d45759947148f51c8abe600d33dcf586dd815ec8ef3a4fba83` *(unchanged)*

---

## 1. Scope Reviewed

- **1,124 Actor Frames (`62` clips across `9` families):** `player` (204f), `camera` (16f), `enemies_standard` (520f: `autonomousInformant`, `cableCarCorrelator`, `fogAnalyticsCloud`, `sutroSignalWitch`, `victorianVendor`), `captain` (384f: Elite `improperSearchDaemon` 164f, Boss `algorithmicModerate` 220f). Unified anti-aliased D-124 ink outlines (`MaxFilter(5)` + `GaussianBlur(0.45)`), connected-component despeckling, pose fixes, `0 / 1,124` border-clipped frames.
- **36 Environment Assets:** Weathered San Francisco buildings (`env_solid_01..14`), Captain cameras (`env_camera_captain_{idle,active}`), 13 street props (3D fluted `trolley_pole`, galvanized-flange `bike_rack`, stepped-shoe `seismic_brace`, 45° chevron 3D `barricade`, 3D Cycles shadow-catcher grounding), and 7 ground tiles.
- **Integrated Renderer & HUD Presentation (`App/`):** Exact screen-space (`WorldProjection.toScreen`) building and upright-prop foreground occlusion over Player and all living enemies (`0.35` alpha, restoring to `1.0`), compact bottom-center control-corridor-clamped boss integrity bar, architectural building cast shadows, world-space camera damage/Lockdown FX, strict `procedural-vfx-003` `playerHit` recipe with dark ink arc backing stroke (`VFXRenderer.swift:441–448`), vector UI-008 detection/quiet/pause icons, `10pt` `DODGE`, centered 2-button `RUN COMPLETE` row, and dark-keylined Player compass ring.

---

## 2. Independent Read-Only Visual QA Scorecards

Three independent read-only visual QA passes evaluated isolated environment props, all 1,124 actor frames, and 20–30+ native iOS Simulator Release whole-game captures (`app-tests-Release`, `run 46667404603`):

### Isolated Environment Props (KerningCop 100-Point Rubric)
- **Score:** **`96 / 100` — `PASS`** (`0` blocking defects; up from `36/100 BLOCK` → `85/100 NEEDS_POLISH` → `96/100 PASS`).
- Breakdown: Projection `20/20`, Material & Style `23/25`, Grounding & Contact Shadows `20/20`, Silhouette & Polish `19/20`, Completeness & Variety `14/15`.

### Isolated 1,124-Frame Actor & Animation Audit (All 9 Families)
- **Character Quality:** **`92 / 100` — `PASS`** (`0 / 1,124` clipped frames).
- **Animation Quality:** **`90 / 100` — `PASS`**.
- Per-family scores (Char/Anim): `cableCarCorrelator` `94/92`, `autonomousInformant` `93/91`, `algorithmicModerate` `93/91`, `player` `93/90`, `victorianVendor` `92/91`, `improperSearchDaemon` `92/91`, `camera` `92/90`, `fogAnalyticsCloud` `90/90`, `sutroSignalWitch` `88/87`.

### Integrated Native iOS Simulator Release Whole-Game Audit (`deaaabc`, `run 46667404603`)

| Category | v2 Baseline | v3 Polish | Final (`deaaabc`) | Verdict (Bar ≥ 90) |
|---|---:|---:|---:|:---|
| 1. Character quality | 72 | 88 | **91 / 100** | **PASS** |
| 2. Animation quality | 68 | 87 | **90 / 100** | **PASS** |
| 3. Environment quality (in-scene) | 64 | 83 | **90 / 100** | **PASS** |
| 4. Art-direction coherence | 66 | 86 | **91 / 100** | **PASS** |
| 5. Gameplay readability (50% scale, grayscale & deuteranopia) | 71 | 84 | **92 / 100** | **PASS** |
| 6. Interface quality | 58 | 86 | **91 / 100** | **PASS** |
| 7. Combat feedback | 74 | 84 | **91 / 100** | **PASS** |
| 8. Overall integrated presentation | 67 | 85 | **91 / 100** | **PASS (0 blockers)** |

- **Colorblind / Grayscale Contrast Audit:** Verified across `03-dense-lockdown-encounter`, `route-competent-boss-combat`, `route-competent-enemy-attack`, `route-competent-success`, and `route-loud-failure` deuteranopia & grayscale plates; vector UI-008 icons, exposure bar fill patterns, and primary/secondary terminal buttons retain clear luminance separation without relying on hue.

---

## 3. Canonical Reproducibility & Automated Evidence

- **OD-4 Blender 4.2.5 LTS Reproducibility:** Official Linux x86_64 Blender `4.2.5 LTS` (`27be13ad2d5a`, tarball SHA-256 `cd28ab8164d88237c0c45a188ef7e4974bcb8c651de15fcbc3635166e584e4b3`), single-threaded deterministic Cycles, fresh two-process clean exports on final revised sources: **`36/36` byte-identical (`0` diffs)**; `scripts/qualify_environment_export.py qualify` = **`PINNED_CANDIDATE_REPRODUCES_APPROVED_OUTPUTS`**.
- **Prop Motion Evidence (`app-tests-Debug`, `run 46667404603`):** `scripts/validate_prop_motion.py` = **`COMPARISON_EVIDENCE_VALID`** (`runs: 4`, `imagesValidated: true`), with shipping prop occlusion isolated during A/B capture via `#if DEBUG || SS_RENDERER_TEST_SUPPORT`.
- **Open Physical/Human Gates (Not Closed Here):** Physical iPhone 12 hardware profiling (`D-020`, `D-021`, `T406`, `T606`, `T901` physical, `T905`, `T1050`) and external human playtests (`T305`, `T903`, `T904`, `T907`, `T908`) remain explicitly open.
