# T305 / SA-004 evidence — `ss-rules-015` 4-profile pacing & style sweep (partial for T305, PASS for Stage A `SA-004`)

**Date:** 2026-11-28  
**Ruleset / Content / Arena:** `ss-rules-015` / `combat-content-010` / `arena-003`  
**Stage B (`T305` / `G-005`) status:** **PARTIAL** — bot pilots are not human playtesters (`D-093`, `D-104`). `T305` and `G-005` remain open until recorded human probes and at least five external participants confirm pacing on physical hardware.  
**Stage A (`D-128` `SA-004`) status:** **PASS** — `competent` legal winning median is **`5:11` (`5.185` minutes, `18,666` ticks across `n = 73/120` wins)**, squarely inside the `D-079` / `E-011` `5:00–8:00` (`5.0–8.0` minute) target band, with `480/480` (`100%`) legal replay digest parity on `x86_64-unknown-linux-gnu` (`swift:6.1-noble`).

---

## 1. Sweep Configuration & Reproducibility

Executed via the Linux Swift 6 Docker harness (`scripts/docker_swift_test.sh`):

```bash
./scripts/docker_swift_test.sh \
  --env SS_HEAT_SEEDS=20 \
  --env SS_HEAT_LEGAL_SEEDS=40 \
  --env SS_HEAT_ALL_PROFILES=1 \
  --env SS_HEAT_REPORT=/out/pacing-ss-rules-015.jsonl \
  -c release -Xswiftc -enable-testing \
  --filter "StageAQualificationTests|heatD083StyleSweep"
```

- **Legal matrix (`480` runs):** seeds `1..40` × `4` pilot profiles (`competent`, `stealth`, `loud`, `firstRun`) × `3` upgrades (`signalJammer`, `ricochetPulse`, `ghostStep`).
- **Sustained diagnostic matrix (`240` runs):** seeds `1..20` × `4` pilot profiles × `3` upgrades with Integrity restored each tick (`sustained = true`).
- **Determinism & Replay Parity:** **`480 / 480` (`100.0%`)** legal runs (both `203` wins, `1` tick-ceiling stall, and `276` player-death failures) reproduced their exact end-of-tick `WorldState.digest()` when re-executed through `Simulation.execute(ReplayEnvelope)`. **`0 / 240`** sustained runs failed.
- **Cross-ISA Anchor (`SA-002`):** `T901` piloted run (`seed = 1`, `ricochetPulse`, `competent`, `17,559` ticks, `outcome = success`) produced SHA-256 digest `2898e8d24d5594d45759947148f51c8abe600d33dcf586dd815ec8ef3a4fba83` on both `x86_64-unknown-linux-gnu` (`swift:6.1-noble`) and `arm64-apple-ios-simulator` / `arm64-apple-macosx15.0` (`Xcode 26.3`).

---

## 2. Legal Run Outcomes & Upgrade Non-Dominance (`E-011`, `E-012`, `SA-004`)

### By Pilot Profile (`480` legal runs)

| Profile | Runs | Legal Wins | Win Rate | Median Win (`m:ss` / range) | Died at M-C | Died at Elite | Died at Boss | Died at Extraction | Stalled |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `competent` | 120 | 73 | 60.8% | **5:11** (4:29–6:21) | 0 | 0 | 43 | 4 | 0 |
| `loud` | 120 | 63 | 52.5% | **5:18** (4:45–6:11) | 8 | 7 | 39 | 3 | 0 |
| `stealth` | 120 | 62 | 51.7% | **4:48** (4:13–5:40) | 0 | 0 | 50 | 8 | 0 |
| `firstRun` | 120 | 5 | 4.2% | **5:59** (5:32–6:14) | 2 | 7 | 101 | 4 | 1 (`M-B`) |

### By Upgrade Across All Profiles (`480` legal runs) & Under `competent` (`120` legal runs)

| Upgrade | All-Profile Win Rate (`n=160`) | All-Profile Median Win | `competent` Win Rate (`n=40`) | `competent` Median Win |
|---|---:|---:|---:|---:|
| `ricochetPulse` | 49.4% (`79/160`) | 4:57 | 67.5% (`27/40`) | 5:02 |
| `ghostStep` | 42.5% (`68/160`) | 5:14 | 60.0% (`24/40`) | 5:14 |
| `signalJammer` | 35.0% (`56/160`) | 5:16 | 55.0% (`22/40`) | 5:23 |

All three upgrades under `competent` sit within a `12.5`-percentage-point win band (`55.0%–67.5%`) and a `21`-second median duration band (`5:02–5:23`), satisfying `D-112` / `D-113` / `E-012` upgrade parity in bot probing without a runaway dominant pick.

---

## 3. Segment Start & Encounter Duration Medians (`arena.md` §5 / `D-079`)

Times in `m:ss` (median with min–max range) at 60 Hz simulation clock:

| Segment / Milestone | `competent` Legal Wins (`n=73`) | `competent` Sustained (`n=60`) | `firstRun` Sustained (`n=59`) | `stealth` Legal Wins (`n=62`) | `loud` Legal Wins (`n=63`) |
|---|---:|---:|---:|---:|---:|
| `Z-01` Residential Wedge (Spawn Alley) | 0:00 (0:00–0:00) | 0:00 (0:00–0:00) | 0:00 (0:00–0:00) | 0:00 (0:00–0:00) | 0:00 (0:00–0:00) |
| `Z-02` Camera Corridor | 0:01 (0:01–0:01) | 0:01 (0:01–0:01) | 0:01 (0:01–0:01) | 0:02 (0:01–0:02) | 0:01 (0:01–0:01) |
| `Z-03` Civic Plaza (`M-A` start) | 0:22 (0:11–0:22) | 0:11 (0:11–0:22) | 0:07 (0:07–0:07) | 0:12 (0:09–0:13) | 0:07 (0:05–0:20) |
| `Z-04` Pressure Route | 0:51 (0:40–0:58) | 0:51 (0:40–0:58) | 0:32 (0:26–0:52) | 0:33 (0:29–0:45) | 0:49 (0:14–1:02) |
| `LockdownEntered` | 1:45 (1:07–2:17) | 1:41 (1:07–2:17) | 1:14 (0:39–2:49) | 1:18 (0:54–1:39) | 1:35 (0:34–2:31) |
| `EliteActivated` | 3:13 (2:34–3:39) | 3:13 (2:34–3:42) | 3:45 (3:04–5:14) | 2:45 (2:14–3:30) | 3:18 (2:52–4:16) |
| `EliteDefeated` | 3:35 (2:58–4:04) | 3:36 (2:58–4:06) | 4:14 (3:28–5:40) | 3:08 (2:38–3:58) | 3:42 (3:16–4:39) |
| `BossActivated` (`D-127` +5s gate breather) | 3:40 (3:00–4:08) | 3:40 (3:00–4:08) | 4:20 (3:40–5:48) | 3:10 (2:40–3:59) | 3:46 (3:18–4:40) |
| `ExtractionArmed` (`BossDefeated`) | 5:03 (4:21–6:16) | 5:04 (4:22–6:15) | 5:47 (5:05–7:25) | 4:37 (4:01–5:27) | 5:07 (4:39–6:03) |
| **Run Complete** (`5:00–8:00` target) | **5:11 (4:29–6:21)** | **5:13 (4:32–6:20)** | **6:02 (5:20–7:45)** | **4:48 (4:13–5:40)** | **5:18 (4:45–6:11)** |

### Encounter & Climax Pacing Observations (`D-127` / `ss-rules-015`)

- **Elite fight duration:** `0:24` median (`0:22–0:36`), followed by the authored **`5.0 s` (`300`-tick) `gate-elite-forward` breather** (`3:35` `EliteDefeated` -> `3:40` `BossActivated`).
- **Captain Court climax duration:** `1:23` median (`1:21–2:35`). Across all `277` non-winning legal runs, **`252` (`91.0%`) reached `BossActivated`** (median `3:49` to reach Court, `0:59` survived in Court), ensuring failures concentrate in the authored climax where `Rehearse Court` (`D-107`) is offered.
- **Lockdown run share:** Lockdown begins at median `1:31` across all winning runs and accounts for **median `70%` (`p10 64%`, `p90 77%`)** of total winning run time.

---

## 4. Systemic Playstyle Differentiation (`D-083`, `D-089`, `D-095`, `D-101`, `D-127`)

| Metric (across `120` legal runs per profile) | `stealth` | `competent` | `loud` | `firstRun` |
|---|---:|---:|---:|---:|
| Heat Informant reinforcements (median / mean) | **0.0 / 0.17** | **3.0 / 2.97** | **6.0 / 5.66** | 3.0 / 2.68 |
| Quiet Approach preserved to `M-C` (`D-101`) | **84 / 120 (70.0%)** | 1 / 120 (0.8%) | **0 / 120 (0.0%)** | 16 / 120 (13.3%) |
| Standard enemies ambushed (`D-089`) | **31.6%** | 8.0% | **3.4%** | 12.9% |
| Cameras destroyed (median) | 6.0 | 8.0 | 8.0 | 7.0 |
| Network Blackout achieved (`8/8` Cameras) | 8 / 120 (6.7%) | 67 / 120 (55.8%) | **92 / 120 (76.7%)** | 41 / 120 (34.2%) |
| Deaths during Extraction (`D-127` pursuit) | **8** | 4 | **3** | 4 |

- **Strategic trade-off confirmed (`D-127` Extraction pursuit vs `D-083` Heat):** `stealth` avoids early Heat reinforcements (`0.0` median vs `6.0` for `loud`) and finishes ~`30 s` faster (`4:48` vs `5:18`), but because `stealth` leaves Cameras alive (`6.7%` Blackout rate), `xp-01..04` Extraction pursuit stays active at run end—producing `8` Extraction deaths vs `3` for `loud` (`76.7%` Blackout rate silences Extraction pursuit).
- **Medals across `203` legal wins (`D-095`):** `BLACKOUT 52%`, `GHOST 22%`, `SWIFT 15%` — all three medals trigger at healthy, non-trivial rates.

---

## 5. Boundary Note (`D-104` / `D-128`)

This sweep closes **`SA-004`** under Stage A (`D-128`), confirming that `ss-rules-015` places bot-piloted competent wins inside the `5:00–8:00` target band with balanced upgrades, meaningful stealth/loud differentiation, and 100% deterministic replay parity. It does **not** close Stage B `T305`, `F-001`–`F-004`, or `G-001`–`G-007`, which remain gated on human participants on physical iPhone hardware.
