# D-134: Readability and export reconciliation

Authority: [accepted intent](../../intent/2026-11-30-readability-reconciliation.md). This extends existing T1058 and BP-007/BP-009 verification without adding a new gameplay system or acceptance-registry gate.

## Mine lethal warning

For an armed receiptMine, or one whose armRemaining is1, while lifeRemaining is greater than1, containment means the Player center is within the mine radius, inclusive. An otherwise lethal mine outside that radius must not independently cause LETHAL THREAT. For the existing radius42, no warning is caused solely by a mine in the42 < center distance <=56 annulus. Other independently lethal threats may still cause the warning.

Scaled mine damage must still exhaust current Integrity to qualify. Damage application, radius, arm/life timing, cap, retirement and all non-mine warning logic remain unchanged. This presentation-only reconciliation supersedes D-127's expanded armed-warning reach, not its gameplay changes. Ruleset/content/arena/replay identities and golden authoritative digests remain unchanged.

## Readability repair boundary

Prioritize Player visibility, attack anticipation and existing motion readability over new material detail. The first pass may change only HUD/caption placement, camera framing or presentation-only occlusion within existing contracts. Preserve captions' meaning, timing and accessibility function; preserve both handedness modes, HUD scaling and input semantics.

Do not infer collision, damage, Camera fields or source contact landmarks from rendered nodes. Do not move authoritative entities, alter combat balance, regenerate or admit art, change authored prop size, or reopen prior Player approval. Source-backed before/after native captures and geometry/lifecycle checks must precede review of each bounded repair. Such evidence does not itself constitute visual acceptance.

## Prop comparisons

Show the current authored-size bike rack and relevant props with the Player in the real renderer, including placement/scale provenance and ground context. Label staged diagnostics explicitly. Distinguish apparent obstruction from incorrect proportions and from unknown source contact roots. Unknown Meshy roots remain unknown; image bounds are not authored landmarks. A specific scale or root correction requires later owner acceptance.

## Canonical export reproducibility

Exact reproducibility means byte-identical approved outputs from one fully pinned canonical environment. Record renderer artifact and checksum, OS/architecture or immutable image identity, Python/dependency identities, export source/input hashes, commands and output hashes. Verify environment identity before claiming canonical execution.

An environment pin is only a candidate until repeated real exports match the unchanged approved outputs. Preserve existing exact assertions and red evidence. Do not update hashes, introduce tolerance or replace approved images to qualify the candidate. Report noncanonical-platform differences separately; these do not qualify that platform and do not waive a canonical failure.

A separately reviewed source/tooling repair may be proposed, but cannot alter approved asset bytes or authored geometry without another admission decision. Missing historical environment provenance is a blocker to the claim, not permission to fabricate it.

## Verification and boundaries

- Exercise mine inside/boundary/outside and former-annulus warning cases, actual unchanged damage behavior, and authoritative replay regressions.
- Exercise readable HUD geometry across supported layouts and legal boss/dense scenes. Retain content and timing; inspect actual images separately.
- Exercise fail-closed environment identity and exact-output comparison with negative cases, then repeated real export runs. Mocks test tooling only.
- Retain prop comparison identities and unmeasured-root limitations.
- Independent review, specification-stack adoption, owner visual acceptance, physical performance, human playability and release remain distinct gates.
