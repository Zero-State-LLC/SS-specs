# D-133 / BP-005 / BP-007: two scale-preserving prop registration corrections

2026-11-29. Technical correction under the existing D-133 environment scope and `arena-presentation-001` ground anchors, tracked by SS-runtime#280. This is not a new art-style decision, whole-scene approval, or physical-device acceptance.

## Observed

Runtime `7ddb432` frames procedural props by centered projected mesh bounds. That does not constrain their authored model-space ground root `(0,0,0)` to the existing `(0.5,0.125)` texture anchor. Blender 4.2.5 LTS source-checkpoint rerenders byte-match the shipping PNGs, so the source measurements apply to the admitted files.

| Prop | Prior root Y | Corrected root Y | Delivery dimensions | Orthographic scale before and after |
|---|---:|---:|---|---:|
| `env_prop_trolley_pole` | 0.10377645 | 0.12500003 | 128x640 | 4.828309059143066 |
| `env_prop_seismic_brace` | 0.12962653 | 0.12499995 | 256x512 | 3.218318462371826 |

The correction only translates the render camera in its image plane. Model geometry, camera orientation, orthographic scale, texture dimensions, runtime draw size, authored world positions and normalized anchors remain unchanged. Decoded border alpha is zero for both outputs. Runtime source regression coverage must verify the root against the contract, preserve exact orthographic scale, regenerate the outputs and compare their hashes with this catalog.

The canonical catalog records the corrected PNG SHA-256 values before runtime adoption:

- trolley: `e69be8ab20f639a79d0a92e98a4a71f0f068ad1119935330c3a0524a132da59e`
- brace: `1fa1f492a5116a223675c22dbcd4d5fbf2b02a47d5e13355959b5f3a8be43483`

## Explicitly not resolved

- The bike rack source root is Y=0.34572974, not 0.125. Registering that center-ground root on the same canvas without clipping requires a large scale change in the measured candidate. Do not silently shrink it or move authoritative geometry. Its existing bytes remain unchanged pending a source-registration decision.
- The six Meshy prop contact roots have not been independently established by this procedural-source probe. No family-wide registration claim follows.
- The current scene exporter fails to establish the promised legal-fight scenario (SS-runtime#279). Its green result is not whole-scene acceptance.
- The Linux receipt-test creation-time precondition is defective (SS-runtime#278), independently of these art corrections.
- Physical iPhone D-020/D-021 60 FPS evidence remains BLOCKED. No collision, speed, event timing, digest or `ss-rules-015` change is authorized or included.

After runtime synchronization, retain the spec-first pin/parity checks and exact-head macOS scene capture before reviewing the corrected placement in the full scene. Do not close #280 merely because these two props are fixed.

## Resolution Addendum — 2026-12-01 (D-135 / D-138)

All **10 upright street props** (all 6 Meshy 7 `.glb` hero props + all 4 procedural Blender props) have now been measured directly from 3D Blender `4.2.5 LTS` (`27be13ad2d5a`) vertex geometry via `art/environment/check_prop_registration.py` (never inferred from sprite alpha bounds) on `SS-runtime#301@cd168b68` (`5/5` CI GREEN, run `46812456581`):

| Prop | Source | 3D Ground Root `(x, y, z)` | Projected `rootXY` | `orthoScale` | Pure Translation to `(0.5, 0.125)` Safe? | Disposition (`D-138`) |
|---|---|---:|---:|---:|---|---|
| `env_prop_trolley_pole` | Procedural | `(0.0, 0.0, 0.0)` | `(0.50000, 0.12500)` | `4.833795` | YES | Contract-registered `(0.5, 0.125)` |
| `env_prop_seismic_brace` | Procedural | `(0.0, 0.0, 0.0)` | `(0.50000, 0.12500)` | `3.362614` | YES | Contract-registered `(0.5, 0.125)` |
| `env_prop_bike_rack` | Procedural | `(0.0, 0.0, 0.0)` | `(0.50000, 0.35769)` | `2.570393` | NO (`-34.12px` bottom clip) | 100% authored scale accepted (`9/9` visual QA PASS); clip-guarded |
| `env_prop_barricade` | Procedural | `(0.0, 0.0, 0.0)` | `(0.49445, 0.30058)` | `4.130034` | NO (`-23.15px` bottom clip) | Omitted from upright props (`omittedDecorationIds`); clip-guarded |
| `env_prop_street_tree` | Meshy 7 GLB | `(0.0116, 0.0304, -0.9528)` | `(0.50112, 0.20919)` | `2.203244` | NO (`-14.95px` bottom clip) | 3D-measured; 100% authored scale accepted (`PASS`) |
| `env_prop_hydrant_meters` | Meshy 7 GLB | `(-0.4595, 0.3265, -0.9520)` | `(0.23160, 0.09769)` | `1.951836` | NO (`-51.15px` right clip) | 3D-measured; 100% authored scale accepted (`PASS`) |
| `env_prop_newsbox` | Meshy 7 GLB | `(-0.0008, -0.0131, -0.9519)` | `(0.50886, 0.14794)` | `2.078566` | YES (`+0.42pt, +1.47pt`) | 3D-measured; bytes frozen per `D-135`/`D-138` (`PASS`) |
| `env_prop_bus_shelter` | Meshy 7 GLB | `(0.0099, 0.1565, -0.7742)` | `(0.48246, 0.23147)` | `3.657366` | NO (`-19.77px` bottom clip) | 3D-measured; 100% authored scale accepted (`PASS`) |
| `env_prop_parklet` | Meshy 7 GLB | `(0.0627, -0.1233, -0.3504)` | `(0.52998, 0.34724)` | `3.632666` | NO (`-64.22px` bottom clip) | 3D-measured; 100% authored scale accepted (`PASS`) |
| `env_prop_signal_mast` | Meshy 7 GLB | `(0.2090, 0.0613, -0.9520)` | `(0.68978, 0.13718)` | `2.222848` | NO (`-26.44px` left clip) | 3D-measured; 100% authored scale accepted (`PASS`) |

Under **D-138**, owner accepted 100% authored scale across all 10 upright props (backed by `9/9 PASS` visual comparisons in `authored-prop-comparison/`), closing `SS-runtime#280`, `#297`, and `T1066`. `SS-runtime#278`, `#279`, and `#282` are also resolved and CI-tested on `#286`/`#301@cd168b68`. Physical `iPhone 12` `D-021` 60 FPS evidence remains honestly open pending Stage B hardware capture.
