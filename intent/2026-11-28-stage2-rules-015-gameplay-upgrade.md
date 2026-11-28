# Stage 2 Gameplay, Arena Lock-In, and Medal Tuning (`ss-rules-015`)

- **Date:** 2026-11-28
- **Status:** accepted
- **Decision:** D-127

## Context

With Stage 1 (`visual-language-002`, `clip-metadata-002`, `arena-presentation-001`, `presentation-assets-004`, and `run-shell-001`) landed at zero gameplay-digest drift on `ss-rules-014`, Stage 2 advances the authoritative gameplay, pathfinding, hazard warning, and medal rules as an explicit versioned ruleset upgrade.

## Scope (`ss-rules-015` / `civic-seam-content-010` / `civic-seam-arena-005`)

1. **Blackout-gated Extraction pursuit (`xp-01..04`):** Network Blackout never blocks Extraction arming (`encounter-objectives.md`), preserving both objective lanes. During the 300-tick Extraction countdown while the Player stands inside Phoenix Steps and `networkBlackout == false` (`< 8/8` Cameras destroyed), up to four aware `autonomousInformant` pursuers spawn across the run from `extractionPressureSockets` (`xp-01..04`) at `remainingTicks` `299, 239, 179, 119` under `SpawnFairness`. Achieving `8/8` Network Blackout yields a clean, uncontested Extraction (`0` pursuit spawns).
2. **Improper Search Daemon Dijkstra pathfinding:** During `PURSUIT`, `improperSearchDaemon` (`radius = 26`) uses the body-clear corner Dijkstra search (`CaptainPath`) around live solids so an island or column in `Z-05` never wedges the elite.
3. **Authority Court rear barrier lock-in:** Activating `algorithmicModerate` (`bossActivated`) closes both `gate-mc-forward` and `gate-elite-forward` (delaying closure of `gate-elite-forward` until the Player's circle clears its threshold east into `Z-06`), preventing kiting the Captain back into `Z-05`.
4. **Tactical cover evaluation (`arena-layout.md`):** Evaluates promoting `parklet` / `bus_shelter` props to permanent solids and retains the 14 permanent solids so every consecutive zone pair preserves its 128-unit critical traversal width and all 18 Camera sockets retain unobstructed sight/target fairness.
5. **`LETHAL THREAT` on armed Vendor mines:** Extends presentation-only `LethalWarning` (`D-119`) so an armed (or 1-tick-from-arming) `receiptMine` whose scaled damage would exhaust Player Integrity raises `LETHAL THREAT` when the Player is within `mine.radius + player.radius`.
6. **Medal calibration (`run-shell.md` § 12):** Redefines `SURGICAL` around whole-run discipline (`player.damageTaken <= 75` cumulative Integrity lost across the run, preventing automatic Court-restore grants after heavy early damage) and tightens `SWIFT` from `5:30` (`19,800` ticks) to `4:45` (`17,100` ticks).
7. **Editorial fix (`bosses.md`):** Renumbers the duplicate second `BO-010` golden vector row (`zero Cameras destroyed`) to `BO-013`.
