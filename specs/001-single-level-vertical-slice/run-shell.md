# Run Shell — Title, Pause, and Terminal Surfaces

Status: CANONICAL
Feature: SS-001
Contract version: `run-shell-001`

> **Canonical shell contract (D-126).** Promotes the title, pause, and terminal surfaces to canonical authority so launch, in-run pause navigation, Settings access, Court rehearsal, Daily Run medals, and terminal reporting share one deterministic presentation boundary.

## 1. Why this exists

`FR-004` requires that a restart restore the complete initial authoritative
state for the selected Replay Identity, and gate `B003` verifies it. Until
recently the only way to reach that restart was a touch anywhere once the run
stopped, and no surface told the player the run had ended.

That blocks `T903`/`T904`. Playtest evidence asks humans to play runs and
report; a tester who cannot tell that a run ended, cannot tell whether it was
won, and restarts by reaching for a screenshot cannot produce clean evidence.

## 2. Scope

This document covers all three shell surfaces: the **title surface** the app presents on launch, the **pause surface** presented when an active run is paused or interrupted, and the **terminal surface** it presents once a run is over.

Neither shell surface is a HUD element. `hud-tutorial-001` owns the layout
table for HUD present *during play*; a surface shown after the run has ended
does not belong in it, on the same footing as the upgrade selection overlay.

## 3. Terminal outcomes

A run is over when its outcome is terminal. `RunOutcome` distinguishes:

| Outcome | Terminal | Meaning |
|---|---|---|
| `playing` | no | run in progress |
| `upgradeSelectionPending` | **no** | paused for a choice; the run continues |
| `success` | yes | Extraction held |
| `failure` | yes | Player Integrity exhausted |
| `invalid` | yes | run cannot be scored |

`upgradeSelectionPending` being non-terminal is load-bearing rather than
incidental. Treating "not playing" as "finished" made the first touch at the
upgrade gate restart the run, with the card-selection path unreachable behind
it. Any consumer MUST test for a terminal outcome, never for the absence of
`playing`.

## 4. Presentation

While the outcome is terminal:

- A single centred panel is presented over a scrim.
- The panel states the outcome, using the copy in section 5.
- The panel carries two controls: Restart, the primary control, and Share (§ 11).
  After a death in the Captain Court it also carries Rehearse Court (§ 14).
- Under the outcome it shows the run card (§ 11).
- No tutorial card is presented. A finished run has nothing left to teach.
- The panel is centred on the safe rectangle and is unaffected by handedness,
  which reflects only the movement stick and Dodge.
- The control is at least 44 × 44 points, consistent with every other
  interactive rectangle.

Presentation only. No simulation tick occurs while the run is terminal, the
state digest is unaffected, and no authoritative field is introduced.

## 5. Exact copy

| Outcome | Primary copy |
|---|---|
| `success` | `RUN COMPLETE` |
| `failure` | `PLAYER DOWN` |
| `invalid` | `RUN INVALID` |
| restart control | `RESTART` (D-120) |
| title, start control | `START` (D-120) |
| title, settings control | `SETTINGS` (D-120) |
| pause heading | `PAUSED` (D-126) |
| pause, resume control | `RESUME` (D-126) |
| pause, restart control | `RESTART` (D-126) |
| pause, settings control | `SETTINGS` (D-126) |
| pause, return-to-title control | `TITLE` (D-126) |
| title, daily label | `DAILY RUN · <YYYY-MM-DD>` (UTC date of the seed) |
| share control | `SHARE` |
| rehearse control | `REHEARSE COURT` |
| rehearsal, `success` | `REHEARSAL COMPLETE` |
| rehearsal, `failure` | `REHEARSAL DOWN` |

`RUN COMPLETE` and `PLAYER DOWN` are the words `audio-haptics-001` already uses
for these events in its accessibility captions ("Run complete", "Player down"),
uppercased per the `hud-tutorial-001` presentation rule. They are reused rather
than authored, so caption and panel cannot drift apart.

`RESTART`, `START`, and `SETTINGS` preserve the exact D-120 labels, and D-126 adds the dedicated Pause overlay controls (`RESUME`, `RESTART`, `SETTINGS`, `TITLE`) resolving § 8.1 without adding clutter to the terminal card.

## 6. Restart

Restart is reachable **only** from the control on this panel. A touch elsewhere
on a terminal screen does nothing.

This is a deliberate narrowing. Restart-on-any-touch always worked, but it fired
without the player having been told the run was over, and a tester reaching for
a screenshot would trigger it. The trade is that a broken control would strand
the player, so the control's geometry is required to satisfy section 4 at every
supported safe rectangle.

Restart behaviour itself is unchanged and continues to satisfy `FR-004` and
gate `B003`.

## 7. Decisions this surface owed

Each item below is resolved in the section it names; returning to the title is
resolved in § 8.1 (`D-126`) via the dedicated Pause surface so the terminal
panel stays narrow.

### 7.1 RESOLVED (D-120) — shell control copy

§ 5 owns `RESTART`, `START`, and `SETTINGS`. They are the strings the surfaces
already show. `RESTART` is `FR-004`'s own noun; `START` and `SETTINGS` name the
two title actions in § 8. The contract records them. It does not rename them
and it does not add a control.

### 7.2 RESOLVED (D-081) — What else, if anything, the surface reports

The run receipt carries diagnostic identity and statistics, including seed,
elapsed ticks, damage dealt and taken, numeric Exposure peak, Cameras destroyed,
Network Blackout and boss phases. These receipt fields are not a requirement
to display them all. FR-045 separates receipt evidence, the terminal card, and
Share. Testers use the evidence-only seed for `T903`/`T904`; the card uses the
highest Detection State, not numeric Exposure.

Resolved by D-081: the terminal surface shows the run card in § 11. The seed
itself stays evidence-only; the player sees the date it came from.

### 7.3 RESOLVED — a title surface exists

Decided 2026-09-06. See section 8.

The deciding argument was not presentation. `SettingsView` was reachable only
from Pause, during a run, so a player could not set handedness before playing.
A left-handed `T903`/`T904` participant would have had to begin a run, pause,
change handedness and restart — contaminating the onboarding-comprehension data
those playtests exist to collect. A launch surface is the natural place to fix
that, and section 7.4 is resolved with it.

### 7.4 RESOLVED — Settings is reachable from the title surface

Decided 2026-09-06. See section 8. Pause remains the in-run entry point; the
title surface is the second, and the only one available before a first run.

### 7.5 RESOLVED (D-119) — the lethal-warning copy row

`hud-tutorial-001` § Lethal warning gives the row: `LETHAL THREAT`. The trigger
is the accepted option 2 (a lethal threat), derived in presentation. The
Lockdown and Extraction preemptors stay, and this one outranks both.

## 8. Title surface

The app presents the title surface on launch. No simulation tick occurs while it
is presented, on the same principle as `PC-008` for pause.

It offers exactly two actions:

| Control | Effect |
|---|---|
| Start | begins today's Daily Run (§ 10) |
| Settings | presents the existing settings surface |

Nothing else. No run history screen, no statistics, no continue, no difficulty
choice, no meta-progression of any kind — those are the expansion this level
defers. The one stored run the app keeps is today's best, which exists only to
drive the ghost (§ 10) and is never listed. The title shows the Daily Run label
from § 5 under the wordmark.

- The wordmark identifies the product.
- Controls are at least 44 x 44 points, consistent with every interactive
  rectangle, and horizontally centred so neither handedness is favoured.
- The surface is presentation only: it introduces no authoritative state and
  cannot affect the state digest or a run receipt.
- Settings reached from the title surface governs the run that follows it,
  through the same `PresentationSettings` path Pause already uses. `ER-007`
  continues to hold — a settings change moves nothing but the declared
  presentation metadata.

### 8.1 Returning to the title and the Pause surface (D-126)

A run reaching a terminal outcome presents the terminal surface (section 4), **not** the title surface. Restart from the terminal panel begins a new run directly, keeping the terminal panel narrow as specified in section 6.

Pressing the HUD Pause control during an active run (or leaving the foreground under § 13.1) freezes authoritative simulation (`PC-008`), clears held movement input and any buffered Dodge (`PC-009`), and presents a centered **Pause surface** (`PAUSED`) over a scrim instead of jumping directly into Settings:

| Control | Effect |
|---|---|
| `RESUME` | dismisses the Pause surface and resumes the run without advancing ticks while paused |
| `RESTART` | dismisses Pause and restarts the run from tick 0 on the current seed (`FR-004`, `B-003`) |
| `SETTINGS` | opens `SettingsView` as a modal sheet over Pause; dismissing Settings returns to the Pause surface |
| `TITLE` | ends the paused session cleanly without writing a terminal receipt and returns to the title surface (§ 8) |

Every Pause control is at least 44 × 44 points, centered inside the safe rectangle, VoiceOver-labeled, and scrollable at 200% Dynamic Type.

## 10. Daily Run and ghost (D-081)

### 10.1 The daily seed

Every run started from the title uses the seed for the current UTC calendar
date, so every player sees the same Camera layout that day.

```text
dayKey    = year * 10000 + month * 100 + day          (UTC, as UInt64)
candidate = SplitMix64.mix(dayKey ^ 0x5353_4441_494C_5900 ^ salt),  salt = 0, 1, 2, …
seed      = the first candidate whose camera placement selects and passes its runtime asserts
```

The date is read once, when Start is pressed. Restart keeps the run's seed, so a
run started before midnight UTC restarts on the same layout. The seed is an input
to the Replay Identity like any other: the simulation never reads a clock.

### 10.2 The ghost

The ghost is the player's best successful run on the same seed and the same
Replay Identity. Best means success in the fewest ticks. It is replayed from
its recorded commands, one tick for each tick of the live run, and drawn as a
translucent Player silhouette.

- **Presentation only.** It has no collision, damage, audio, haptics, targeting,
  or effect on any authoritative field, digest, or receipt.
- It stops at its own terminal tick and fades out.
- It is discarded when the Replay Identity (ruleset, content, arena, replay
  schema) differs from the live run's, or when its replay fails to reproduce
  its stored digest.
- It is on by default and can be turned off in Settings (`PresentationSettings`).
  `ER-007` holds.

### 10.3 Daily city flavour (D-099)

Presentation only. Each Daily Run takes a look from its UTC day key, through
the same SplitMix64 mix as § 10.1 (salt 0), one field per byte of the mix:

| Field | Values |
|---|---|
| Grade (world colour grade) | `CLEAR`, `OVERCAST`, `GOLDEN HOUR`, `NIGHT SHIFT` (bits 0–7, mod 4) |
| Fog density | 80%, 100%, 120% of authored opacity (bits 8–15, mod 3) |
| Headline | one of 12 authored lines (bits 16–23, mod 12) |

- **Headlines:**
  1. `FOG ADVISORY IN EFFECT`
  2. `NEW CAMERAS APPROVED OVERNIGHT`
  3. `CIVIC SEAM REOPENS AFTER REVIEW`
  4. `TEMPORARY ORDER EXTENDED`
  5. `QUIET HOURS ENFORCED`
  6. `TRANSIT PATROL DOUBLED`
  7. `INDEPENDENT REVIEW SCHEDULED`
  8. `PUBLIC SAFETY NOTICE POSTED`
  9. `NETWORK MAINTENANCE TONIGHT`
  10. `PHOENIX STEPS LIGHTS RESTORED`
  11. `CURFEW RUMOURS DENIED`
  12. `OBSERVATION WEEK BEGINS`

  None is a real organization, place outside the level, or person.
- **Where it shows:** the title shows the headline under the Daily Run label,
  and the grade and fog apply to the world layer for every run that day.
- **Limits:**
  - fog density never exceeds what § 8b and the readability floor allow
    (fog still thins in a fight);
  - `NIGHT SHIFT` darkens the ground, never actors, telegraphs, or Camera
    fields, and actor outlines (§ 8b) keep contrast;
  - nothing here enters the digest or the receipt.

## 11. Run card and Share (D-081)

Under the outcome, the terminal surface shows:

| Row | Source |
|---|---|
| date | the Daily Run's UTC date |
| time | elapsed ticks as `m:ss` |
| cameras | `destroyed / 8`, plus `NETWORK BLACKOUT` when all eight fell |
| peak detection | the highest Detection State reached |
| ghost | success only: `NEW BEST` when this run replaced the stored best, otherwise the time behind it as `+m:ss`. Omitted on failure, and when no best exists |

Share opens the system share sheet with a plain-text summary of the same rows
and the game's name. It shares nothing else: no seed, no receipt, no identifier.

**Incident report (D-112).** The summary is written as the authority's own
paperwork. It has one line per item, in this order:

```text
Surveillance Survivor
INCIDENT REPORT · DATE <YYYY-MM-DD>        (`INCIDENT REPORT` alone without a date)
OUTCOME: SUBJECT EXTRACTED                 (failure: SUBJECT DETAINED; invalid: REPORT VOID)
TIME UNDER OBSERVATION <m:ss>
CAMERAS TAMPERED WITH <destroyed/8>[ NETWORK BLACKOUT]
PEAK DETECTION <STATE>
GHOST <value>                              (only when the card has the row)
MEDALS <NAMES>                             (§ 12, only when earned; always last)
```

The on-screen card is unchanged. RS-016 still holds.

## 12. Medals (D-095)

One level needs more than one way to win. A successful run can earn any of
five medals. Each is derived from the run's own authoritative event stream and
terminal state, so a replay of the run earns the same medals. None is
authoritative state, and none changes rules, the digest, or the receipt.

| Medal | Earned when the run succeeds and |
|---|---|
| `GHOST` | the authoritative `quietApproach` (exposure.md, D-101) is still `true`: the Detection State never reached `tracked` before M-C activated |
| `SHADOW` | no Transit Patrol member was alerted before M-A's first `waveStarted` (slipped past) |
| `BLACKOUT` | Network Blackout (all eight Cameras destroyed) |
| `SURGICAL` | cumulative Integrity lost across the run is at most 75 (`player.damageTaken <= 75`, `D-127`) |
| `SWIFT` | elapsed time is under 4:45 (17,100 ticks, `D-127`) |

- **On the run card:** a `MEDALS` row lists the medals earned, each marked
  `NEW` if this is the first time today. A failed run shows no medal row, and neither does a successful run that
  earned no medal.
- **On the title:** under the Daily Run label, the five medals for today's
  seed show as earned or not yet earned, by shape (filled or outlined) as well
  as colour. This is today's goal list, and the only run history shown.
- **Storage:** medals earned today are stored locally with the day's best run
  (§ 10.2), keyed by seed and Replay Identity. A new day starts empty.
- **Share** (§ 11) appends the earned medal names.
- `GHOST` and `BLACKOUT` pull in opposite directions by design: stealth and
  loud each have a medal of their own.

## 13. Interruptions (D-106)

A phone run is interrupted by calls, notifications, Control Center and app
switches. PC-008 already guarantees that none of these adds a tick. This section
specifies what the player sees when they return.

### 13.1 Leaving the foreground

When the app leaves the foreground while a run is in progress (`playing`), the
run enters Pause exactly as if the player had pressed the Pause control. The
Pause surface is presented, held input and a buffered Dodge are cleared
(PC-009), and no tick occurs. Returning to the foreground does **not** resume
the run; the player resumes it from the Pause surface.

- "Leaving the foreground" is the first moment the app stops being active,
  including a transient interruption that never reaches the background
  (an incoming call banner or Control Center).
- If Pause is already presented, nothing changes.
- The title surface, the terminal surface, the 2-second intro and the upgrade
  selection need no change: none of them advances a tick. If the intro was
  running, it continues from where it stopped.
- This is presentation only: no authoritative state, digest or receipt
  changes. A run interrupted and resumed is tick-for-tick identical to the same
  commands without the interruption (`B-004`).

### 13.2 Audio interruptions

When the system interrupts the game's audio session (a call, an alarm, Siri),
every game sound stops. When the interruption ends, the music state is restored
from the current authoritative state; one-shot sound effects that were cut off
are not replayed. This is the same whether or not the run is paused: Pause does
not silence music today, and this section does not change that.

### 13.3 Reduced Motion follows the system on first launch

Until the player changes Reduced Motion in Settings, its value is the iOS
Reduce Motion accessibility setting, read at launch. Once the player sets it in
Settings, the stored choice is kept and the system setting is no longer
consulted. Every other setting keeps its current default.

## 14. Court rehearsal (D-107)

Almost every failed run ends in the Captain Court. A retry costs about four
minutes of near-identical play before the fight resumes (intent
`2026-10-29-court-rehearsal`). A rehearsal lets the player practise the fight
without replaying the level, and without touching the Daily Run's record.

### 14.1 When it is offered

The terminal surface shows **Rehearse Court** as a secondary control beside
Restart when, and only when:
- the outcome is `failure`, and
- the Captain activated in this run (`bossActivated` was emitted).

That includes a failed rehearsal, so the player can rehearse again. It is never
offered after `success`, `invalid`, or a death before the Court.

### 14.2 What it starts from

At the tick on which `bossActivated` is emitted in a run, the runtime keeps a
copy of the complete authoritative state after that tick, including the D-096
court-threshold Integrity restore.

Rehearse Court resumes the simulation from that copy:
- **No intro.** The D-098 intro is not shown.
- **Input cleared**, as on Restart (PC-009).
- **No tutorial lines.**
- **No ghost** is drawn.

The copy is held in memory for the current Daily Run seed only:
- It is replaced when a later run on that seed reaches the Court.
- It is discarded when a run on a different seed starts, and when the app is
  terminated.
- It is never written to disk.

### 14.3 A rehearsal is not a run

- It earns no medals (§ 12).
- It never becomes the stored best or the ghost (§ 10.2).
- It is not written to the local receipt archive (D-059).
- Share is not offered.
- Its terminal panel uses the rehearsal copy in § 5 and a run card with a
  single `REHEARSAL` row: the Court time as `m:ss`.
- Restart from a rehearsal begins the Daily Run from its first tick, exactly as
  § 6. A rehearsal never changes the seed.

### 14.4 Determinism

A rehearsal is deterministic: the snapshot plus the rehearsal's commands always
reproduce it. It is presentation-level reuse of authoritative state, not a new
rule. Nothing here changes a ruleset, content, arena, digest or receipt
definition. Pause, interruptions (§ 13) and input behave exactly as in a run.

## 9. Acceptance vectors

Canonical acceptance vectors for `run-shell-001`.

| ID | Scenario | Expected |
|---|---|---|
| RS-001 | run reaches `success` | panel presents `RUN COMPLETE`, the run card, Restart, and Share |
| RS-002 | run reaches `failure` | panel presents `PLAYER DOWN`, the run card, Restart, and Share |
| RS-003 | touch away from the control on a terminal screen | nothing happens; run stays terminal |
| RS-004 | touch on the control | run restarts and satisfies `B003` |
| RS-005 | upgrade selection open | no terminal panel; the touch selects a card |
| RS-006 | terminal screen at the smallest supported safe rectangle | panel and control fully on screen; control at least 44 × 44 |
| RS-007 | tutorial card active when the run ends | card is not presented |
| RS-008 | cold launch | title surface presented; no simulation tick occurs |
| RS-009 | Start | a run begins from the authored initial state on the § 10.1 daily seed |
| RS-010 | Settings from the title, handedness changed, then Start | the run honours the changed handedness |
| RS-011 | Settings from the title | digest and receipt unchanged but for declared presentation metadata (`ER-007`) |
| RS-012 | run reaches a terminal outcome | terminal surface presented, not the title surface |
| RS-013 | the same UTC date on two devices | the same seed and Camera layout |
| RS-014 | a ghost is present | the live digest and receipt are identical to a run without the ghost |
| RS-015 | a stored best from a different Replay Identity | no ghost |
| RS-016 | Share | the summary contains the § 11 rows and no seed or identifier |
| RS-017 | run ends in failure with a stored best | no ghost row (a failed run is never "faster") |
| RS-018 | a success that stayed below `tracked` until M-C | `GHOST` earned |
| RS-019 | a success where a patrol member was alerted before M-A | no `SHADOW` |
| RS-020 | a success with 76 cumulative damage taken / with 75 | no `SURGICAL` / `SURGICAL` (`D-127`) |
| RS-021 | a failed run that would otherwise qualify | no medals |
| RS-022 | a replay of a medal run | the same medals |
| RS-023 | a second run today earns `GHOST` again | `GHOST` shown, not marked `NEW` |
| RS-024 | any success | `GHOST` is earned exactly when the authoritative `quietApproach` (exposure.md, D-101) is still `true` at the end of the run |
| RS-025 | run in progress; the app becomes inactive (call banner, Control Center) | Pause surface presented; held input and buffered Dodge cleared; no tick while inactive |
| RS-026 | run in progress; app backgrounded for 10 s, then foregrounded | Pause surface still presented; the run does not resume until the player resumes it; zero added ticks |
| RS-027 | Pause already presented when the app becomes inactive | no change |
| RS-028 | title, terminal or upgrade-selection surface when the app becomes inactive | that surface is unchanged on return |
| RS-029 | the same commands with and without an interruption and resume | identical digest and receipt |
| RS-030 | audio interruption begins and ends during a run | all game audio stops at the start; the music state for the current authoritative state is restored at the end |
| RS-031 | first launch with iOS Reduce Motion on / off and no stored setting | Reduced Motion on / off |
| RS-032 | the player has set Reduced Motion in Settings, then iOS Reduce Motion changes | the stored choice is kept |
| RS-033 | run fails after `bossActivated` | terminal panel offers Restart (primary) and Rehearse Court |
| RS-034 | run fails before the Court, or succeeds | no Rehearse Court control |
| RS-035 | Rehearse Court | play resumes from the state after the `bossActivated` tick, including the court restore; no intro, no tutorial lines, no ghost; input cleared |
| RS-036 | rehearsal ends | rehearsal copy and a `REHEARSAL` card; no medals, no Share, best and ghost unchanged, nothing archived |
| RS-037 | rehearsal fails | Rehearse Court is offered again from the same snapshot |
| RS-038 | Restart from a rehearsal | the Daily Run starts at its first tick on the same seed |
| RS-039 | the same snapshot and rehearsal commands twice | identical digests |
| RS-040 | a later run on the same seed reaches the Court | its snapshot replaces the earlier one |
| RS-041 | Share after a success / a failure / an invalid run | the second line is `INCIDENT REPORT · DATE <date>`; the third is `OUTCOME: SUBJECT EXTRACTED` / `SUBJECT DETAINED` / `REPORT VOID` |
| RS-042 | Share | the rows read `TIME UNDER OBSERVATION`, `CAMERAS TAMPERED WITH`, `PEAK DETECTION`; medals stay last |
| RS-043 | Pause pressed during an active run | `PAUSED` overlay presents `RESUME`, `RESTART`, `SETTINGS`, and `TITLE`; held input cleared; zero ticks advance |
| RS-044 | `SETTINGS` opened from Pause and dismissed | returns to `PAUSED` overlay with updated presentation settings applied live (`ER-007`) |
| RS-045 | `RESTART` pressed from Pause | dismisses Pause and restarts initial authoritative state on the same seed (`B-003`) |
| RS-046 | `TITLE` pressed from Pause | returns cleanly to the title surface with zero simulation ticks on title and no terminal receipt archived |
