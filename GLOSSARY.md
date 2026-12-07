# Visual production language

Shared terms for the character, device and environment review process.

## Language

**Grounded dynamic motion**:
Clear weight transfer with subtle differences between release phases, while retaining the character's restrained movement character.
_Avoid_: Extra bounce, faster-looking jog

**First sample**:
An initial visual proposal that establishes a family's appearance or role before detailed expansion. It is not an accepted family.
_Avoid_: Finished family, approved asset

**Visual acceptance**:
The owner's explicit approval of the appearance and motion presented for review. Technical verification and silence are not visual acceptance.
_Avoid_: Tests passed, implicitly approved

## Release & Input Language

**TestFlight RC**:
A Stage A qualified build with zero-digest hardening and admitted procedural audio, ready for external human playtesters.
_Avoid_: Production-ready, Shipped, Final release

**Expansion Gate**:
The canonical v1 vertical-slice finish line (`EXPANSION_GATE_PASSED`): TestFlight RC plus physical `D-020`/`D-021` hardware evidence, at least five external playtest sessions, and the post-playtest ruleset convergence.
_Avoid_: Finish line, Stage A, Beta complete

**Zero-digest hardening**:
A presentation, performance, or verification improvement that preserves byte-identical authoritative simulation digests.
_Avoid_: Gameplay fix, Balance tweak, Ruleset bump

**Floating-stick leashing**:
A touch-control behavior where the virtual stick origin smoothly follows a thumb dragged past the stick radius so directional reversals stay immediate.
_Avoid_: Floating stick, Loose stick, Deadzone shift
