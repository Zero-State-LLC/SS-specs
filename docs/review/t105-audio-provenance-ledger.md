# T105 / D-077 / D-138 — Standing Audio & External UI Provenance Ledger

**Created:** 2026-12-01 (Decision `D-138`, `SS-specs/main@c5243d9b` / `SS-runtime#301@cd168b68`)  
**Purpose:** Track the final non-Blender/non-Meshy provenance items honestly without inventing missing records:
1. Owner ElevenLabs commercial subscription-date attestation covering admitted legacy `LC-010` + Hexwire `D-077` audio cues (`T105`).
2. Tracking the 2 approximate-substitution audio cues scheduled for procedural DSP replacement before external TestFlight (`D-138`).
3. Owner provenance acknowledgement/waiver for the 32 pre-existing `D-039` external-origin 2D/UI sprites (`28` HUD/UI + `4` fog/motifs).

---

## 1. ElevenLabs Commercial Subscription-Date Attestation (`T105` — Owner Fill-In Slot)

> **Do not commit invoices, card numbers, or account credentials.** Fill in only the non-sensitive commercial tier and active coverage window from the owner ElevenLabs billing portal to close `T105`:

| Field | Value |
|---|---|
| **Account Holder / Rights Owner** | Zero State LLC (owner account) |
| **ElevenLabs Commercial Plan Tier** | `PENDING_OWNER_ENTRY` *(e.g. Starter / Creator / Pro)* |
| **Paid Commercial Coverage Window** | `PENDING_OWNER_ENTRY` *(e.g. YYYY-MM-DD through YYYY-MM-DD)* |
| **Covers Legacy `LC-010` Freeze (`3b20d88`, 2026-08-24)** | `PENDING_OWNER_CONFIRMATION` |
| **Covers Hexwire `D-077` SFX Generation (2026-09-28)** | `PENDING_OWNER_CONFIRMATION` |
| **Eleven Music Platform Condition Check** | `EXEMPT_FOR_HEXWIRE_SFX` *(D-077 admits SFX only; legacy `LC-010` music loops covered by legacy commercial tier)* |
| **Owner Sign-Off Date** | `PENDING` |

---

## 2. Admitted Audio Inventory (46 Event/Music IDs → 38 `.m4a` Files in `RuntimeAssets/`)

### A. Legacy `LC-010` ElevenLabs Commercial Cues (`adaptedAdmitted` from `3b20d88`)

| Asset ID(s) | Delivered `.m4a` File | Catalog SHA-256 (prefix) | Status / Notes |
|---|---|---|---|
| `ambience_civic_seam` | `amb_san_francisco_city_identity_loop.m4a` | `cbe1a1480758` | Admitted (`LC-010`) |
| `boss_defeated` | `stinger_atlanta_final_blind_spot.m4a` | `7c1a66fcb336` | Admitted (`LC-010` single stinger) |
| `boss_phase_*` (×4), `lockdown_enter` | `sfx_boss_activated.m4a` | `c724600ade8d` | Admitted (`D-075` / `LC-010`) |
| `boss_telegraph_temporaryOrder`, `camera_hit_02` | `sfx_camera_scan_sweep.m4a` | `b156b0016193` | Admitted (`D-075` / `LC-010`) |
| `camera_critical` | `sfx_city_state_changed.m4a` | `a3a9c05a1918` | Admitted (`LC-010`) |
| `camera_destroy` | `sfx_lpr_destroyed.m4a` | `e0aa3408e2d0` | Admitted (`LC-010`) |
| `camera_field_off` | `sfx_blind_spot_field_loop.m4a` | `247ae03c3d2f` | Admitted (`D-060` / `LC-010`) |
| `camera_hit_01`, `impact_enemy` | `sfx_countermeasure_hit.m4a` | `e53e6f194c9e` | Admitted (`LC-010`) |
| `camera_network_tamper` | `sfx_coordination_changed.m4a` | `9f9c9045d3c8` | Admitted (`LC-010`) |
| `daemon_dash` | `sfx_louisville_map_redaction.m4a` | `23a1587a7a5d` | Admitted (`LC-010` single SFX) |
| `daemon_query` | `sfx_director_decision.m4a` | `44b46b6e026e` | Admitted (`LC-010`) |
| `exposure_state_up` | `sfx_suspicion_tier_up.m4a` | `2d46ca1776dd` | Admitted (`LC-010`) |
| `extraction_armed` | `sfx_extraction_opened.m4a` | `c34afa630173` | Admitted (`LC-010`) |
| `extraction_reset` | `sfx_los_angeles_private_network_persist.m4a` | `45ec46e41ee1` | Admitted (`LC-010` single SFX) |
| **`extraction_tick`** | `sfx_interactable_activate.m4a` | `f2a11ac09639` | **Approximate substitution — scheduled for ~90 ms procedural DSP replacement in pre-TestFlight polish PR (`D-138`)** |
| `music_boss` | `music_san_francisco_boss_loop.m4a` | `914470f84a0f` | Admitted (`LC-010`) |
| `music_boss_publicSafety` | `music_atlanta_boss_phase_1_loop.m4a` | `b394e5058798` | Admitted (`LC-010`) |
| `music_boss_civilLiberties` | `music_atlanta_boss_phase_2_loop.m4a` | `6c83a1f64970` | Admitted (`LC-010`) |
| `music_boss_temporarySafeguard` | `music_atlanta_boss_phase_3_loop.m4a` | `06a1cb7cd37a` | Admitted (`LC-010`) |
| `music_boss_independentReview` | `music_atlanta_boss_phase_4_loop.m4a` | `147dc7ba4db4` | Admitted (`LC-010`) |
| `music_explore` | `music_san_francisco_run_loop.m4a` | `f85878eeb38f` | Admitted (`LC-010`) |
| `music_extraction` | `amb_shared_smart_downtown_loop.m4a` | `12032d7bc674` | Admitted (`LC-010`) |
| `music_lockdown` | `amb_shared_retail_security_zone_loop.m4a` | `220079cf8fee` | Admitted (`LC-010`) |
| `music_terminal` | `amb_shared_gated_serenity_loop.m4a` | `95e430d90883` | Admitted (`LC-010`) |
| `network_blackout` | `sfx_build_synergy_changed.m4a` | `fbe38e284752` | Admitted (`LC-010`) |
| `player_damage` | `sfx_player_damaged.m4a` | `7519c9f11714` | Admitted (`LC-010`) |
| `player_death` | `sfx_player_defeated.m4a` | `fa349aa9178f` | Admitted (`LC-010`) |
| **`player_dodge`** | `sfx_san_francisco_hidden_sensor_fog.m4a` | `d6e925e76822` | **Approximate substitution — scheduled for ~180 ms procedural DSP replacement in pre-TestFlight polish PR (`D-138`)** |
| `run_success` | `sfx_extraction_completed.m4a` | `89f08682e582` | Admitted (`LC-010`) |
| `upgrade_selected_*` (×3) | `sfx_upgrade_selected.m4a` | `65caef38aa65` | Admitted (`LC-010`) |
| `weapon_civic_pulse` | `sfx_weapon_fire.m4a` | `5cf3464bc30c` | Admitted (`LC-010`) |

### B. Sibling-Product Hexwire `D-077` ElevenLabs SFX (`originalAccepted`)

| Asset ID | Delivered `.m4a` File | Catalog SHA-256 (prefix) | Source |
|---|---|---|---|
| `boss_telegraph_safetyRationale` | `trace_warning.m4a` | `9a44bc9f450e` | `original://Hexwire/Sounds/sfx/trace_warning.mp3` |
| `boss_telegraph_narrowTailoring` | `mech_autocannon.m4a` | `202019147d9d` | `original://Hexwire/Sounds/sfx/mech_autocannon.mp3` |
| `boss_telegraph_independentReview` | `agi_attack_burst.m4a` | `0fedc271d659` | `original://Hexwire/Sounds/sfx/agi_attack_burst.mp3` |

### C. Project-Original `D-126` Cues (`originalAccepted` — No ElevenLabs Dependency)

| Asset ID | Delivered `.m4a` File | Catalog SHA-256 (prefix) |
|---|---|---|
| `music_observed` | `music_observed.m4a` | `65667569477c` |
| `music_terminal_defeat` | `music_terminal_defeat.m4a` | `7cfff7a0eb1b` |
| `music_terminal_victory` | `music_terminal_victory.m4a` | `099252e2d0e6` |
| `player_lethal_warning` | `player_lethal_warning.m4a` | `53b61836f10d` |

---

## 3. Owner Provenance Waiver — 32 Pre-Existing `D-039` 2D/UI & Fog/Motif Sprites (`D-138`)

- **Scope:** `28` UI/HUD/control/telegraph/objective PNGs in `surveillance_ui.spriteatlas` + `4` Art-25D fog/motif PNGs (`env_fog_high`, `env_fog_low`, `env_motif_broadcast_glyph`, `env_motif_phoenix`), all `32/32` present and SHA-256 matched in `contracts/asset-catalog-001.json` (`originalAccepted`).
- **Honest Gap:** Unlike the `1,160` Blender `4.2.5 LTS` / Meshy 7 assets under `SS-runtime/art/`, these `32` pre-existing `D-039` / `T602` PNGs do not have editable source masters checked into `SS-runtime/art/`.
- **Recorded Owner Decision (`D-138`, 2026-12-01):** Owner explicitly acknowledges and waives retroactive source-master reconstruction for these `32` owned Zero State delivery originals. No provenance is fabricated.
