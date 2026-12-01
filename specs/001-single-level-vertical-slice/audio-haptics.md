# Audio and Haptics Contract

Status: CANONICAL  
Contract version: `audio-haptics-001`

Audio and haptics project authoritative events. They never create, delay, cancel, or acknowledge gameplay state.

## Mix buses

| Bus | Default | Range |
|---|---:|---:|
| Master | 100% | 0–100 |
| Music | 70% | 0–100 |
| Effects | 85% | 0–100 |
| Haptics | 80% | 0–100 |

Settings are local, independent, applied live on change, and excluded from replay authority. The legacy `Voice/captions` slider bus is retired (`D-126`): no voice-over audio assets exist in SS-001, and on-screen captions are governed by the explicit Captions mode (`Important` / `All` / `Off`) below.

### Persistent engine and per-cue calibration (D-126)

Runtime audio playback MUST use a single persistent `AVAudioEngine` graph initialized at launch with pre-decoded `AVAudioPCMBuffer` assets in memory, a bounded 8-voice `AVAudioPlayerNode` priority pool, and one shared `AVAudioUnitTimePitch` node for pitch-shifted variants (`camera_network_tamper` and stealth takedown `impact_enemy`) — never spawning or starting a fresh `AVAudioEngine` or decoding `.m4a` files on the main thread during gameplay ticks. Each `asset-record-001` audio/music entry may specify an optional `gainDb` trim (`-48` to `+12` dB) and `deliveredSha256` digest of the bundled `.m4a` asset so loud or bright cues (`camera_hit_02`, `exposure_state_up`) remain spectrally and dynamically balanced without altering mix-bus sliders.

## Priority

1. Player death and lethal warning
2. Boss major telegraph and Extraction completion
3. Lockdown and Detection State escalation
4. Camera destruction/Tamper and objective completion
5. Player damage and hostile projectile
6. Weapon/Civic Pulse and Camera impact
7. UI
8. ambience

At most eight effects voices play simultaneously. A higher-priority event steals the oldest lowest-priority voice; ties steal oldest sequence. Music and voice/captions do not consume effect voices.

## Event map

| Event | Audio ID | Haptic |
|---|---|---|
| Weapon fired | `weapon_civic_pulse` | none |
| Enemy hit | `impact_enemy` | none |
| Player damaged | `player_damage` | light |
| Dodge start | `player_dodge` | light |
| Camera hit | `camera_hit_01/02` alternating by Camera hit count | light |
| Camera critical | `camera_critical` | warning |
| Camera destroyed | `camera_destroy` then `camera_field_off` then `camera_network_tamper` (same tick; D-060) | rigid |
| Detection escalated | `exposure_state_up` | warning |
| Lockdown entered | `lockdown_enter` | heavy |
| Upgrade selected | `upgrade_selected_<id>` | success |
| Elite telegraph | `daemon_query` or `daemon_dash` | warning |
| Boss phase | `boss_phase_<id>` | heavy |
| Boss major telegraph | `boss_telegraph_<attack>` | warning |
| Boss defeated | `boss_defeated` | success |
| Extraction armed | `extraction_armed` | success |
| Countdown second | `extraction_tick` | light |
| Extraction reset | `extraction_reset` | warning |
| Run success | `run_success` | success |
| Player death | `player_death` | heavy |
| Lethal warning (D-119) | `player_lethal_warning` | warning |
| Network Blackout | `network_blackout` | success |

## Coalescence

- Weapon fire: maximum one voice per 6 ticks.
- Enemy impacts: maximum two voices per tick; use highest actual damage then lowest target ID.
- Player damage: maximum one voice/haptic per 15 ticks.
- Lethal warning (D-119, D-126): the haptic and `player_lethal_warning` cue fire on the rising edge, and again only after the warning has been off for 60 ticks. `player_lethal_warning` is priority 1 and registered in `presentation-assets-004` `audioEventIds`, backed by an original project-owned two-tone civic proximity warning master (never reusing `trace_warning`, `player_death`, `player_damage`, or `sfx_boss_activated`). If unbacked, the haptic and `LETHAL THREAT` caption remain the carriers.
- Camera hits: one per Camera per tick.
- Multiple Camera destructions: play one destruction per Camera, but one Tamper cue whose pitch variant encodes count 1, 2, or 3+.
- Detection transitions: one old-to-final cue per tick.
- Countdown: one cue when displayed integer changes.

## Music states

`explore → observed → lockdown → boss → extraction → terminal`

Music crossfades over 1.0 seconds except terminal, which begins within 100 ms. Music state reads the authoritative run state; crossfade time is presentation-only. Reduced sensory settings may disable music layers without changing cues/captions.

Each state names one music asset, and ambience is a separate bus. These are asset identities, not event IDs — they are continuous beds, so they carry no priority, coalescence, or voice cost, and they never consume an effects voice.

| Music state | Asset ID |
|---|---|
| explore | `music_explore` |
| observed | `music_observed` (distinct tension bed; must not alias `music_explore` once admitted) |
| lockdown | `music_lockdown` |
| boss | `music_boss` |
| extraction | `music_extraction` |
| terminal (fallback) | `music_terminal` |
| terminal (victory) | `music_terminal_victory` (falls back to `music_terminal` when unbacked) |
| terminal (defeat / invalid) | `music_terminal_defeat` (falls back to `music_terminal` when unbacked) |
| (ambience bed) | `ambience_civic_seam` |

`presentation-assets-004` registers them as `musicAssetIds` so the runtime bundle filter can reach them; without that registration a delivered music file is unreachable and cannot ship. Outgoing beds MUST `.stop()` once their crossfade reaches zero gain so silent player nodes do not consume mixer CPU. A state whose asset is not accepted falls back cleanly (or plays no music), and the run continues on the remaining beds.

### Network Blackout drop (D-088, D-126)

On `allCamerasDestroyed` both the current music bed and `ambience_civic_seam` duck to silence over 0.1 s,
hold silence for 1.0 s, and return over 0.5 s. The existing `network_blackout`
cue plays at the start of the silence, so the payoff is heard alone against true silence. This is
presentation only: the music state machine does not change, and captions and
haptics are unchanged.

### Boss phase beds

The `boss` state is one state, and the Algorithmic Moderate passes through four canonical phases inside it. The state machine does not change: the run is in `boss` throughout. What changes is which bed that state plays.

| Boss phase | Asset ID |
|---|---|
| Public Safety | `music_boss_publicSafety` |
| Civil Liberties | `music_boss_civilLiberties` |
| Temporary Safeguard | `music_boss_temporarySafeguard` |
| Independent Review | `music_boss_independentReview` |

Phase is authoritative run state, so selecting the bed from it introduces no new authority. A phase change crossfades over the same 1.0 seconds as any other music transition, and phase cannot move backward, so the beds only ever escalate.

A phase whose bed is not accepted falls back to `music_boss`. That keeps the encounter scored when the set is incomplete, which is the same partial-coverage rule the visual clips follow.

## Accessibility

Every safety-critical audio event has a visual caption/event equivalent. Haptics are never the only carrier. Captions identify source direction in eight sectors when the source is offscreen. Caption history retains the last eight messages and is cleared on restart.

**On-screen captions (D-094).** At most **three** captions are visible at once,
each for 2.5 seconds, with safety-critical captions (damage taken, telegraphs,
detection rising, Lockdown, extraction) taking precedence over routine ones.
A caption setting offers **Important** (the default: safety-critical only),
**All**, and **Off**. Under Off, safety-critical events still carry a visual
equivalent (HUD state change, telegraph, VFX), so this rule still holds.
Routine captions (weapon fired, impact, civic pulse) appear only under All.
The history above is unchanged.

### Captain and Daemon captions (D-111)

Every attack caption names the attack's **form** first, because that is the safety information, and then the authority's justification. Phase and defeat captions carry the satire. Captions are at most 40 characters, so they fit the caption column uppercased. VoiceOver reads them in sentence case.

| Event | Caption |
|---|---|
| Safety Rationale telegraph | `Cone: for your safety` |
| Narrow Tailoring telegraph | `3 bolts: narrowly tailored` |
| Temporary Order telegraph | `Field: temporary, indefinitely` |
| Independent Review telegraph | `Ring, 1 gap: independently reviewed` |
| Daemon query telegraph | `Query: just a quick search` |
| Daemon dash telegraph | `Dash: reasonable suspicion` |
| Phase → Public Safety | `Public Safety: nothing to hide?` |
| Phase → Civil Liberties | `Civil Liberties: duly balanced` |
| Phase → Temporary Safeguard | `Safeguard: until further notice` |
| Phase → Independent Review | `Review: the Authority finds no fault` |
| Captain defeated | `Authority defeated: no further questions` |

Cue IDs, priorities, haptics and caption classes are unchanged.

## Acceptance vectors

| ID | Scenario | Expected |
|---|---|---|
| AH-001 | nine simultaneous effects | priority/age voice stealing; max eight |
| AH-002 | three Camera destructions same tick | three breaks, one 3+ Tamper cue |
| AH-003 | repeated contact damage | one cue per 15 ticks |
| AH-004 | audio/haptics disabled | gameplay digest unchanged |
| AH-005 | offscreen major telegraph | directional caption present |
| AH-006 | Reduced Flash/Motion | cue meaning unchanged |
| AH-007 | each Captain and Daemon telegraph | caption starts with its form (`Cone`, `3 bolts`, `Field`, `Ring, 1 gap`, `Query`, `Dash`) |
| AH-008 | every D-111 caption | at most 40 characters |
