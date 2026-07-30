# Decoded Human — Character Bible v1.0

*Locked 2026-07-29, after two rounds of Higgsfield test renders (portraits, then narrative scenes). Living reference from here — check it before writing any character prompt, the same way `Content Bible.md` gets checked before an editorial decision.*

## What This Replaces

Every prior episode (S01E01–S01E11 and the S01E12–S01E20 production plans) used generic, anonymous, wobbly MS-Paint stick figures — a different improvised figure per scene, no recurring identity. This bible retires that approach entirely, effective for every episode produced from this point forward.

**Scope: this character replaces every human figure in every scene, in every episode.** It is not a host, narrator, or named protagonist with its own personality — it's a single canonical human template that plays every role the narration needs (the person being tickled, the procrastinator, the decision-maker, the one on the phone). Variation between appearances is limited to what a scene actually requires: hairstyle, skin tone, or an accessory essential to a specific role (a doctor's coat, a police cap) — the six Absolute Rules below never vary underneath that.

**Style decision (deliberate, not incidental):** renders come out with clean, uniform-thickness linework, not the old wobbly hand-drawn look. This is a conscious pivot to a house style, chosen because it fits an evidence-based, documentary-toned channel better than an amateur-doodle look does. If the hand-drawn charm is missed, preserve it in bounded ways only — slightly imperfect line ends, a touch of frame-to-frame wobble in animation, hand-drawn arrows/annotation marks — never by making the character's own linework uneven again.

---

## Core Silhouette (Never Changes)

- Head is **45–50% of total character height** — perfectly circular.
- Tiny torso.
- Extremely thin stick arms and legs.
- Small simple hands and feet.
- Must read as a recognizable silhouette alone, no color or detail needed.

## Face

- Two large oval black eyes.
- Small white catchlights.
- Tiny simple mouth — **always present**, even in poses where the character isn't talking.
- No nose.
- Thick floating eyebrows — these carry most of the emotion, not the mouth.

## Signature Feature — The Hair Tuft

One single curved strand of hair, same length, same thickness, always curving the same direction. This is meant to be as recognizable as Tintin's quiff — it does not change per scene, per episode, or per character role.

## Accent Color

Everything else is pure black and white. **Teal** is the one accent color, reserved for:
- the brain-reveal panel and its contents (see Psychology Identity, below)
- highlighted ideas, arrows, graphs, neurons, synapses

Never used on clothing (the character has none — see below) and never used as a second, competing accent.

## Clothing

None. No shirt, no pants, no shoes, no hat, no glasses. Pure stickman. Accessories are added only when a specific scene role requires one (a stethoscope for a doctor, a cap for a specific profession) — never decoratively, and never in a way that competes with the silhouette.

## Expressions

Eyebrows do almost all of the acting:
- **Curious** — one eyebrow raised
- **Confused** — eyebrows slanted, asymmetric
- **Realization** — both eyebrows high
- **Embarrassed** — eyebrows curved upward
- **Fear** — eyebrows high, pupils tiny

## Psychology Identity — The Schematic Head-Reveal

This is the character's tie to the show's actual premise ("decoding" the human mind), and tested as the strongest single element of the whole design across both render rounds.

A faint dashed circular seam runs around the edge of the head, like a blueprint or schematic line. During an explanation beat, one section of that seam opens like a hinged diagram panel, revealing a simple glowing brain outline, a few neuron sparks, or a small gear — always in the single teal accent color, everything else staying black and white. The effect closes when the explanation ends.

**Hard constraints, added after the panel overshot in testing:**
- The open panel covers **roughly a quarter of the head, never close to half** — it's a peek inside, not a viewscreen replacing the face.
- The dashed seam **never detaches from the head** or appears as a separate floating ring. If a render produces a disconnected second circle, that render is rejected and regenerated, not used as-is.

## Animation Rules

Movement reads as energetic and slightly bouncy — squash and stretch, a touch of overshoot, quick anticipation before a motion. Think expressive character-animation timing applied to a minimal stick figure, not a static cardboard cutout.

## Absolute Rules — The Six Things That Never Change

1. Head size (45–50% of height, perfectly circular)
2. Eye shape (large oval, white catchlight)
3. Eyebrow thickness
4. Hair tuft (curve, length, thickness, direction)
5. Body proportions (tiny torso, thin limbs)
6. Line thickness (clean, uniform — never wobbly)

---

## Production Note — This Spec Is Not Yet Consistency-Safe on Its Own

Two rounds of unedited Higgsfield test renders (a full body/schematic/thumbnail-crop pass, then five action poses, three two-character interactions, and one complex explanatory scene) confirmed the design itself works — composition holds up even with two oversized heads sharing a tight frame, the character stays legible at real thumbnail scale (176×99 px), and the head remains the visual focal point even against a busy whiteboard-and-chart scene.

But independent text-prompted generations do not reliably hold the "six things that never change" list above. Across nine narrative-scene test renders: the hair tuft came out a different shape in every single render, the torso was clearly rendered in some and nearly absent in others, eyebrow thickness varied, and one render (a running pose) omitted the mouth entirely.

**This means prompt text alone is not sufficient for production use.** Before this character is used in a real episode, it must be trained as a reusable Higgsfield Soul/character from this locked specification, and every future generation should reference that trained character rather than re-describing it from scratch in each prompt. Until that training is done and validated, treat any new render against this spec as a draft, not a final asset.

## Test Validation Log

- **Round 1 (portrait tests):** neutral full-body pose, schematic head-reveal, thumbnail-scale bust crop. Silhouette, eyes, and the head-reveal all passed; eyebrows and hair tuft already showed drift between renders.
- **Round 2 (narrative-scene tests):** five single-character action poses (walking, pointing, running, thinking, surprised), three two-character interactions (tickling, phone call, handshake), one complex explanatory scene (desk, whiteboard, charts, neurons, head-reveal), and a real 200px-wide downscale legibility check. Composition passed outright. Consistency drift was confirmed and is more visible in full-body/action poses than portraits. The head-reveal panel's size and the seam's attachment to the head were identified as needing explicit constraints, now folded into this bible above.
