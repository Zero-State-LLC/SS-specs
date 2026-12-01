# HUD, Controls, and Tutorial Contract

Status: CANONICAL  
Contract version: `hud-tutorial-001`

## Reference canvas and adaptation

HUD authoring uses an 844 × 390-point landscape reference canvas after safe-area insets over the full-bleed `.resizeFill` gameplay viewport (`D-125`). Runtime scales uniformly by:

`scale = min(safeWidth / 844, safeHeight / 390)`

The scaled canvas is centered inside the safe rectangle so Dynamic Island and home-indicator regions never clip HUD bars, labels, or touch targets while the 2.5D world fills the physical screen edge-to-edge. HUD scale setting multiplies non-control HUD by 1.0, 1.15, or 1.30; controls remain at least their baseline size. No gameplay state depends on points, scale, safe area, or handedness.

## Default right-handed layout

| Element | Reference anchor | Size |
|---|---|---|
| Movement stick | (104, 286) | 144 × 144 |
| Dodge button | (760, 286) | 88 × 88 |
| Pause | (806, 36) | 44 × 44 |
| Player Integrity | (24, 24), top-left | 220 × 20 |
| Exposure bar | (422, 26), top-center | 300 × 24 |
| Detection label | (422, 54), top-center | 180 × 24 |
| Combat objective | (24, 58), top-left | 300 × 48 |
| Camera objective | (24, 110), top-left | 180 × 28 |
| Boss Integrity | (422, 82), top-center | 360 × 24 |
| Extraction countdown | (422, 134), center | 220 × 56 |
| Upgrade badge | (760, 88), top-right | 64 × 64 |
| Context tutorial | (422, 318), bottom-center | max 520 × 56 |

Left-handed mode reflects movement stick and Dodge across x=422. Pause and informational HUD do not move. Every interactive rectangle is at least 44 × 44 points and remains inside the safe canvas.

## Visibility rules

- Player Integrity: always during gameplay.
- Exposure and Detection State: appear before first possible Camera contact and remain.
- Combat objective: always, using current graph node.
- Camera counter: hidden until first Camera damage, unless pinned in settings.
- Boss bar: only while boss active or during a phase-transition cue.
- Extraction countdown: only while armed and Player is inside; locked contact instead shows prerequisite.
- Upgrade badge: after selection.
- Integrity notches: exactly three, adjacent to current Camera target while damageable and in range; persist for 90 ticks after a Camera hit.

## Exact copy

| Event/state | Primary copy |
|---|---|
| First movement | `MOVE` |
| First visible field | `CAMERA FIELDS RAISE EXPOSURE` |
| First contact | `BREAK LINE OF SIGHT TO RECOVER` |
| First damageable Camera | `MOVE TOWARD A CAMERA TO SHOOT IT • 3 HITS • DESTRUCTION ADDS EXPOSURE` |
| Wave with heat reinforcements | `REINFORCEMENTS +<n> • <STATE>`, e.g. `REINFORCEMENTS +2 • HUNTED` |
| First unaware enemy on screen | `UNSEEN ENEMIES HOLD • STRIKE FIRST FOR TRIPLE DAMAGE` |
| First patrol cone on screen (D-098) | `PATROL • STAY OUT OF THE CONES • WALK PAST OR STRIKE` |
| Camera destruction | `+150 TAMPER` |
| M-A complete | `CHOOSE ONE COUNTERMEASURE` |
| M-C activation | `LOCKDOWN` |
| Locked Extraction contact | `DEFEAT THE CURRENT AUTHORITY` |
| Extraction armed | `PHOENIX STEPS OPEN` |
| Network Blackout | `NETWORK BLACKOUT 8/8` |
| Quiet approach lost (D-101) | `QUIET APPROACH LOST` |
| Boss activation with quiet approach (D-101) | `QUIET APPROACH • INTEGRITY <n>`, e.g. `QUIET APPROACH • INTEGRITY 90` |
| Lethal warning (D-119) | `LETHAL THREAT` |

Copy is uppercase in visual presentation but exposed to VoiceOver in sentence case. Captions use the same semantic message without requiring uppercase pronunciation. VoiceOver for the lethal warning is "Lethal threat."

## Lethal warning (D-119)

Presentation only. It reports state. It does not change damage, timing, events, the gameplay digest, or the receipt, and it does not bump the ruleset or any content identity.

The warning is on when either predicate below is true. Both run on copies of the Player's damage remainder. The contact predicate also copies the contact accumulator. Nothing is written back.

**Discrete telegraph.** One attack telegraph whose resolve removes Integrity, evaluated as if that telegraph resolved on this tick. Sum the authored damage of the parts that contain the Player, then scale that sum with the damage-taken rule (`player-controller.md` § Damage response) on a fresh copy of the remainder, in the resolve's hit order. If the Integrity that would be removed is greater than or equal to current Integrity, the warning is on.

Contains means the Player is inside the volume that resolve already tests, including solid occlusion where that resolve uses it:

- Safety Rationale, Narrow Tailoring, and Independent Review (`bosses.md`). Narrow Tailoring's three bolts and Independent Review's five fired bolts are one telegraph; a bolt whose corridor does not contain the Player adds nothing.
- The Improper Search Daemon's query, while its telegraph is active. Each circle that contains the Player adds its 14.
- The Sutro Signal Witch's cast telegraph. The bolt is sampled at the Player's current position, because that is when its fire samples. It contains the Player when that bolt would hit them, and a solid that would consume the bolt first means it does not.
- An armed `receiptMine` (`armRemaining == 0`), or one with `armRemaining == 1`, while `lifeRemaining > 1` (`D-134`): contains the Player only when the Player center is within `mine.radius`, inclusive (`42` units), and its scaled `mine.damage` would exhaust current Player Integrity. Do not add Player body radius. This reconciles warning containment with unchanged damage geometry and supersedes only D-127's expanded armed-warning clause. See [readability reconciliation](readability-reconciliation.md).

These do not trip it. Temporary Order and the Fog Analytics Cloud pulse add Exposure. The Correlator charge telegraph and the Daemon dash telegraph deal contact, which the horizon counts once the contact is happening. The Vendor's throw telegraph places an unarmed mine and removes no Integrity until armed.

**Contact horizon.** Use the aware enemies who are contacting the Player this tick, the three-highest cap, and the rate-then-id ordering from `player-controller.md`. Replay 60 ticks of that constant rate through the contact accumulator and the damage-taken rule, on copies. If that copy's Integrity reaches 0, the warning is on. An enemy that is not contacting this tick is left out. Sixty ticks is one second at the 60 Hz simulation.

**Card.** While the warning is on, the safety card is `LETHAL THREAT`. It outranks Lockdown and both Extraction lines. It replaces the tutorial card and does not change tutorial progress. Hiding tutorials does not hide it. The 300-tick card cap does not retire it.

**Carriers.** The haptic is `warning`, on the rising edge, and it may fire again only after the warning has been off for 60 ticks. The cue id `player_lethal_warning` is priority 1 in `audio-haptics.md` and is registered in `presentation-assets-004` `audioEventIds` (`D-126`) so an admitted original master plays on the rising edge alongside the `warning` haptic and `LETHAL THREAT` card (falling back silently when unbacked). Reduced Motion keeps the caption. The hunted-state chevrons in `visual-assets.md` stay that state's carrier; this warning adds no second chevron.

## Tutorial state machine

`T0_MOVE → T1_FIELD → T2_CONTACT → T3_CAMERA_DAMAGE → T4_UPGRADE → COMPLETE`

- T0 completes after cumulative Player displacement reaches 96 units.
- T1 becomes eligible on first selected Camera entering the inner viewport; completes after 60 presented ticks.
- T2 activates on first Camera contact; completes when contact becomes zero for 30 consecutive ticks.
- T3 activates when a damageable Camera first becomes a valid target; completes on its first valid impact or after 300 eligible ticks.
- T4 activates on M-A completion and completes on accepted upgrade choice.
- Only one tutorial card is visible. Higher safety messages replace it without changing tutorial progress, in this order: the lethal warning (D-119), then Lockdown, then Extraction.
- Each card has a maximum visual duration of 300 ticks, but its completion condition remains authoritative where specified.
- Tutorial completion is a local setting. A replay receipt records whether tutorials were enabled, but tutorial state is excluded from gameplay digest.

## Opening and copy timing (D-098)

- **Intro beat.** After Start, a 2-second intro plays before the first tick.
  The title card `THE CIVIC SEAM` with the Daily Run label holds over the
  arena. Then the eight Camera fields power on in stable-ID order over
  1.2 s, each with a short power-up chirp (the `extraction_tick` cue until a
  dedicated power-up cue is admitted). No tick runs during the intro, the
  same principle as the upgrade gate freezing the clock, so replays are
  unaffected. Any touch skips it. Reduced Motion cuts the sequence to a single
  0.5 s fade.
- **One line at a time.** A tutorial line appears at the first moment its
  subject is on screen, never all at once at spawn. Only one tutorial line is
  visible at a time; later lines queue. A line never overlaps the encounter
  label or the upgrade prompt: those take precedence, and the line waits. A
  new encounter label holds tutorial lines back for 2.5 s, the caption
  duration.
- **Encounter labels** (`MOB ENCOUNTER A`) appear when that encounter
  activates, not before.

## Upgrade selection

Use a protected SwiftUI overlay with three equal cards in canonical order. Each card contains name, one-line role, non-color icon, exact numeric summary, and VoiceOver label. Gameplay commands stop while open as defined by `upgrades.md`. No default choice, timeout, swipe-only action, or randomized order is permitted.

## Exposure presentation

The bar is a 0–1000 projection with threshold notches at 200, 450, 700, and 1000. State uses label, icon shape, bar pattern, and color:

| State | Shape/pattern |
|---|---|
| Hidden | open eye/slack dotted fill |
| Observed | half eye/diagonal fill |
| Tracked | bracket eye/cross fill |
| Hunted | boxed eye/dense chevron |
| Lockdown | sealed eye/solid segmented fill |

Transitions use a 180-ms outline emphasis. Reduced Motion uses an immediate swap. Reduced Flash forbids full-screen luminance changes.

**Quiet approach (D-101).** While `quietApproach` is `true` and M-C has not
started, a `QUIET` tag sits under the bar, beside the state label, with the
hidden-state open-eye glyph. VoiceOver reads it as "Quiet approach: reach the
Lockdown Ring without being tracked for a stronger restore at the Authority
Court." When it is lost, the tag is removed and the caption `QUIET APPROACH
LOST` shows. When M-C starts with it intact, the tag stays, unchanged, until
boss activation, where the restore caption replaces it. The tag is drawn from
authoritative state, so it never disagrees with the rule.

**Tamper floor (D-110).** Once at least one Camera has been destroyed, the bar
shows the Tamper floor (exposure.md, D-084): a heavy vertical marker across the
bar at `min(1000, 150 × destroyed Cameras)`, with a small upward cap under the
bar. It is thicker than the threshold notches, so it reads by weight and shape
as well as colour. It moves up with each destruction and never moves down. The
marker is drawn from the number of destroyed Cameras in the presentation
snapshot, so it never disagrees with the rule. `+150 TAMPER` is unchanged.

## Extraction display

Render `ceil(remainingTicks / 60)` as 5, 4, 3, 2, 1. The ring uses exact tick progress. Leaving the zone immediately hides the active ring and shows `RESET` for 45 presented ticks. Presentation does not drive completion.

## Acceptance vectors

| ID | Scenario | Expected |
|---|---|---|
| UI-001 | 844 × 390 safe canvas | anchors match table |
| UI-002 | handedness toggle | only stick/Dodge reflect |
| UI-003 | HUD scale 130% on smallest target | no clipping; controls remain usable |
| UI-004 | Camera target damaged | three notches show authoritative state |
| UI-005 | tutorial plus Lockdown | Lockdown preempts; tutorial progress preserved |
| UI-006 | leave Extraction at one tick remaining | resets to 300; RESET cue |
| UI-007 | VoiceOver upgrade selection | three ordered complete labels |
| UI-008 | grayscale/reduced presentation | all critical states remain distinct |
| UI-009 | run start | `QUIET` tag shown |
| UI-010 | Detection State reaches `tracked` before M-C | tag removed; `QUIET APPROACH LOST` caption |
| UI-011 | boss activates with `quietApproach` true at 40 Integrity | `QUIET APPROACH • INTEGRITY 90` caption; tag removed |
| UI-012 | no Camera destroyed | no floor marker |
| UI-013 | 3 Cameras destroyed | floor marker at 450 on the bar |
| UI-014 | 7 or more Cameras destroyed | floor marker at the right end (1000) |

## D-103 — combat causality

See [combat-causality.md](combat-causality.md) for collision, damage evidence, weapon anchor, upgrade clarity and bounded history. CC-001–CC-007 cover phases 1–2; CC-008 remains phase 3.
