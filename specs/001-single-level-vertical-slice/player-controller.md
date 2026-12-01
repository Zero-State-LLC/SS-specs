# Player Controller Contract

Status: CANONICAL  
Contract version: `player-controller-001`

## Coordinate and timing model

- Simulation: fixed 60 Hz.
- World unit: 1/64 authored arena cell.
- Authoritative position and velocity: signed fixed-point integers with 1/256-world-unit precision.
- Player collision: circle, radius 18 world units.
- Spawn health: `player.integrity` (150, D-092) Integrity.
- Presentation interpolation never feeds simulation state.

## Normalized command

The platform layer samples touch input and submits one command per tick:

```json
{"tick":1,"moveX":0,"moveY":0,"dodgePressed":false}
```

`moveX` and `moveY` are integers in −32767…32767. The platform applies a radial 0.15 dead zone, linearly remaps the remaining magnitude to 0…1, clamps the vector to the unit circle, quantizes half-away-from-zero, and then records it. Replays contain normalized commands, never touch coordinates.

Missing command for a running tick means neutral movement and no button edges. Duplicate, late, or future commands invalidate the run. Pause and app suspension create no simulation ticks.

## Ground movement

| Constant | Value |
|---|---:|
| Maximum speed | 240 world units/second |
| Maximum displacement | 4 world units/tick |
| Acceleration | none; direct analog velocity |
| Facing threshold | input magnitude > 0 |

Velocity is normalized direction × quantized magnitude × 240. Diagonal input cannot exceed maximum speed. The last non-zero movement heading persists while idle.

## Collision

The Player is a circle against authored axis-aligned solid rectangles and arena bounds. For each tick:

1. integrate X displacement and clamp to bounds;
2. if X overlaps a solid, restore previous X;
3. integrate Y from the X-resolved position and clamp;
4. if Y overlaps a solid, restore previous Y.

Solids are checked by ascending stable obstacle ID. Touching is allowed; penetration is not. This produces deterministic wall sliding. Cameras retain their permanent mount collision after destruction. Actors do not block one another.

## Dodge

| Constant | Value |
|---|---:|
| Cooldown | 120 ticks |
| Active duration | 12 ticks |
| Speed | 480 world units/second (8/tick) |
| Direction | current non-zero input, else stored facing |
| Charges | 1 |

`dodgePressed` is a rising-edge command. If ready, dodge begins before movement for that tick and active tick 1 is immediate. Active ticks replace normal movement but use the same collision rules. Collision may shorten the dodge. Baseline dodge grants no damage immunity and no surveillance immunity; `Ghost Step` may add only its specified immunity window. A press while unavailable is ignored and recorded as rejected; it is not buffered.

Cooldown begins on the first active tick. Dodge becomes ready when the current tick is at least `startedAtTick + 120`.

## Damage response

**Damage taken (D-090).** Every Integrity loss the Player would take, from any
source, is scaled by `player.damageTakenPercent` (50) in `combat-content-009`.
Each loss adds `amount × percent` to an authoritative remainder in hundredths;
the Integrity removed is `remainder ÷ 100` (integer division), and the rest is
carried forward. Over any run exactly the stated percentage lands, with no
rounding drift. Receipts record Integrity actually removed.

Contact damage is continuous and has no invulnerability window. The sum is capped to the three highest simultaneous threat rates, ordered by rate descending then stable entity ID. Integrity clamps to 0…`player.integrity`. Player death resolves before objectives or Extraction on the same tick.

## Accessibility and layout

Default is left virtual stick, right dodge button, top-corner pause; handedness mirrors stick and dodge. Control placement may change, but normalized commands and mechanics may not. Touch targets are at least 44×44 points and remain inside safe areas on every target device.

- **Floating-origin virtual stick (D-126):** While idle, the movement stick renders at its resting `UI-001` anchor. When a touch begins anywhere inside the active `stickZone` (excluding Pause and Dodge hit rects), the stick base relocates to that touch-down point for the duration of that touch and returns to the resting `UI-001` anchor on release or cancel. Multi-touch sequences simultaneously starting Stick and Dodge in a single touch callback MUST route both touches independently without dropping either.
- **2.5D camera-space stick mapping & sub-unit presentation (D-125, D-126, D-137):** Screen-space stick deflection `(ux, uy)` (screen `+X` right, `+Y` up) maps through the magnitude-preserving inverse `-45°` ground rotation `wx = (ux + uy)/√2`, `wy = (-ux + uy)/√2` **without** inverting the `0.5` presentation Y-scale (`D-137` world-isotropic v1 convention: pushing cardinal screen directions moves along the matching screen axes while preserving exact uniform `240` world-unit speed, radial dead-zone, unit-circle clamping, and frozen `ss-rules-015` replay digests; screen-space diagonal slope is `0.5`, with any Y-scale inversion deferred to `ss-rules-016`). Presentation snapshots expose exact fractional Q8 world positions (`Double(raw) / 256.0`) rather than integer-truncated coordinates so slow and diagonal motion never stair-steps on Retina displays; authoritative simulation remains 100% integer Q8.

## Golden vectors

| ID | Scenario | Expected |
|---|---|---|
| PC-001 | full right for 60 ticks, no collision | +240 X |
| PC-002 | full diagonal for 60 ticks | distance 240, not 339.4 |
| PC-003 | half magnitude for 60 ticks | distance 120 |
| PC-004 | diagonal into vertical wall | X stops, Y slides |
| PC-005 | dodge full right | at most +96 X over 12 ticks |
| PC-006 | dodge into wall | no penetration; shortened distance |
| PC-007 | dodge press during cooldown | no dodge and one rejection record |
| PC-008 | suspend for ten seconds | zero added ticks/displacement |

## Build-configuration conformance (D-102)

PC-009: In both Debug and Release, a stick touch must produce movement through the scene's next simulation tick; Dodge is delivered once. Pause/resume clears held input and a buffered Dodge without advancing while paused, and restart clears input and returns to the same seed's initial state. Tests must traverse the scene-to-session boundary, not only the controller in isolation.
