# Intent — Stage-1 Civic Seam 2.5D Presentation, Performance, and Shell Upgrade

**Author:** Daniel Meyer
**Date:** 2026-11-28
**Status:** accepted
**Next stage:** `specs/001-single-level-vertical-slice/decisions.md` (`D-122`, `D-124`, `D-125`, `D-126`)

## Problem

1. Shipping `main` renders flat axis-aligned 2D placeholder slabs with `nearestNeighbor` pixel-art constraints (`D-016`), runtime `OutlineTextures` CPU/GPU readbacks, per-tick `SKShapeNode` churn, per-SFX `AVAudioEngine` creation, and eager per-tick `StateDigest` hashing that push frame-time `p95` well past the `16.67 ms` 60 Hz budget.
2. Open trial work (`BP-001` midpoint harness) proved the `+45°` ground rotation + `0.5` Y-scale 2.5D projection direction, but exposed black `solid-footprint` debug slabs, clipped `.aspectFit` letterboxing, frozen `autonomousInformant` pursuit clips (`loop: false`), missing `algorithmicModerate` `idle`/`move` clips, stationary `idle` sliding during unaware drift/patrol movement, walk-through corridor barricades, and unreachable static `env_camera_*` / wall `env_motif_*` bundle entries.
3. Mixing presentation/performance upgrades with authoritative gameplay rule changes would churn golden replay digests before visual and frame-time regressions are isolated.

## Accepted two-stage boundary

- **Stage 1 (this specification slice):** Keep `ss-rules-014`, `civic-seam-content-009`, `civic-seam-arena-004.json`, `camera-placement-001.json`, `runtime-kernel-001.json`, and all four golden fixtures **100% byte-frozen**. Publish `visual-language-002`, `clip-metadata-002`, `arena-presentation-001`, `presentation-assets-004`, and canonical `run-shell-001` (`PAUSED` overlay + floating-origin stick + persistent PCM audio pool + `D-122` keylined Vendor mine ring).
- **Stage 2 (follow-up slice):** Cut `ss-rules-015`, `civic-seam-content-010`, and `civic-seam-arena-005` for Blackout-gated Extraction pursuit, `improperSearchDaemon` corner Dijkstra pathfinding, Authority Court rear barrier lock-in, cover-prop evaluation, and cumulative-damage `SURGICAL` / `4:45` `SWIFT` medal thresholds.
