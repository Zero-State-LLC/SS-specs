# Stage B — Physical Device (`OD-6` / `D-020` / `D-021`) & External TestFlight Playtest Intake (`T305` / `T903` / `T904`)

**Authority:** `D-128`, `D-138` (`SS-specs/main` + `SS-runtime#301@cd168b68` `STAGE_A_QUALIFIED`)  
**Hard Boundary:** Simulator and scripted bot runs satisfy **Stage A** only. **Stage B (`EXPANSION_GATE_PASSED`)** requires real physical iPhone captures and ≥ 5 non-author human playtest sessions.

---

## 1. Approved Physical Device Equivalency Matrix (`D-020` — Accepted under `D-138`)

| Device Class | Approved Physical Hardware | Primary Role in Stage B | Immediate Owner Coverage |
|---|---|---|---|
| **Small Screen** | `iPhone SE (3rd gen)` / `iPhone SE (2nd gen)` (`667 × 375`) | `F-008` / `F-010` / `F-014` touch targets, handedness, compact readability | Opportunistic via external TestFlight wave |
| **Performance Floor** | `iPhone 12` / `iPhone 12 mini` (`844 × 390`, A14, 4 GB RAM) | **`D-021` ceilings (`T406`, `T606`, `T905`), `C-001`–`C-007` (3 consecutive runs)** | **OPEN — recruit TestFlight tester / loaner / device farm** |
| **Current Standard** | `iPhone 15` / `iPhone 16` (`852 × 393`, 60 Hz) | `arm64` hardware replay parity (`B-002`/`D-080`), `T1050` phone interruptions, real touch/feel | **READY NOW (owner physical `iPhone 16`)** |
| **ProMotion (60 Hz Cap)** | `iPhone 15 Pro` / `iPhone 16 Pro` (`874 × 402`, locked to 60 Hz) | `D-019` 60 Hz lock verification on 120 Hz display | Opportunistic via external TestFlight wave |

---

## 2. Immediate Physical `iPhone 16` Qualification Checklist (Standard Class + `T1050`)

1. Build & install shipping `Release` scheme `SSRuntime` from merged `SS-runtime/main` (after `#265 → #276 → #301` + pre-TestFlight polish PR land) onto the owner's physical **iPhone 16** via Xcode.
2. Execute **3 consecutive complete runs** with `-SSQA` (or standard TestFlight release capture) and verify:
   - Frame pacing: `p50 <= 16.67 ms`, `p95 <= 17.0 ms` (`C-002`, `C-003`), `0` memory warnings, `0` serious/critical thermal events.
   - `T1050` lifecycle interruptions: lock screen / app switch mid-combat → resumes cleanly in `PAUSED`; incoming call / audio interruption → audio stops and music bus restores cleanly on resume; first-launch Reduced Motion mirrors iOS setting.
   - Export `DeviceRunEvidence` JSON (`deviceClass: "iPhone 16"`) and `arm64` replay receipt (`run-receipt-002`) confirming bit-exact parity with CI `x86_64` / `arm64` digests (`B-002`).
3. **Important:** Record this run honestly as `deviceClass: "iPhone 16"` (`Standard` class). Do **not** substitute `iPhone 16` (`8 GB` RAM / A18) for the `D-021` **`iPhone 12` (`4 GB` RAM / A14) performance-floor** measurement.

---

## 3. External 5-Participant TestFlight Playtest Protocol (`T305` / `T903` / `T904`, `G-001`–`G-007`)

Recruit **at least 5 people who did not implement Surveillance Survivor** (prioritize including at least 1 tester on `iPhone 12` / `SE 3rd gen` / `15–16 Pro` to collect real-world `D-020`/`D-021` evidence in the same wave).

### Tester Instructions (Zero Verbal Coaching)
1. Install the TestFlight build (`STAGE_A_QUALIFIED` + pre-TestFlight polish PR).
2. Play **1 full onboarding run** with zero verbal explanation from the author; record completion status and any confusion points.
3. After Run 1 ends, leave the terminal card open — observe without prompting whether the tester **voluntarily starts another run** (`G-004`), and time their first competent complete run (`G-005`, target median `5–8 min`).

### 7-Question Post-Session Intake Form (Maps 1:1 to `ExternalEvidence.swift`)

| # | Gate | Question / Observation | Pass Rule (`ExternalEvidence.swift`) | JSON Field |
|---|---|---|---|---|
| 1 | `G-001` | Did the participant complete onboarding without verbal instruction? | `>= 4 / 5` `true` | `completedOnboardingWithoutInstruction` |
| 2 | `G-002` | In their own words, can they accurately explain what **Exposure** does and why breaking Cameras raises risk? | `>= 4 / 5` `true` | `describedExposureCorrectly` |
| 3 | `G-003` | Did any repeated confusion pattern remain unresolved across testers? | `5 / 5` `true` (no unresolved confusion) | `noUnresolvedConfusion` |
| 4 | `G-004` | Did the participant voluntarily begin another run after Run 1? | `>= 3 / 5` `true` | `beganVoluntaryReplay` |
| 5 | `G-005` | Duration (in minutes) of their competent successful run after onboarding (if achieved). | Median in `5.0...8.0` min (`>= 3` samples) | `competentRunDurationMinutes` |
| 6 | `G-006` | When asked what made the game feel distinct, did they identify **surveillance pressure** (rather than generic arena shooting)? | `>= 4 / 5` `true` | `identifiedSurveillanceAsDefining` |
| 7 | `G-007` | Without a legend, could they distinguish all **5 standard enemy roles**, Camera fields, hostile projectiles, and objectives after one run? | `>= 4 / 5` `true` | `distinguishedRolesWithoutLegend` |

### `playtest-evidence-001` JSON Intake Template

Drop the filled JSON file into `PlaytestEvidenceLoader.load(json:)` (create one `T903` and one `T904` record, or pass identical participant rows for both task IDs as expected by `ExternalEvidence.swift:46-75`):

```json
{
  "schemaVersion": "playtest-evidence-001",
  "taskId": "T903",
  "sessions": [
    {
      "participantId": "P-01",
      "completedOnboardingWithoutInstruction": true,
      "describedExposureCorrectly": true,
      "beganVoluntaryReplay": true,
      "competentRunDurationMinutes": 6.2,
      "noUnresolvedConfusion": true,
      "identifiedSurveillanceAsDefining": true,
      "distinguishedRolesWithoutLegend": true
    }
  ]
}
```
