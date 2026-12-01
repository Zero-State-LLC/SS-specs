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
