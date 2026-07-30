# Decoded Human — Timestamped Narration / Visual Production Guide → Generated Assets

You are going to generate the visual assets for a Decoded Human episode, one image per **timestamp**, not one per scene number.

Input comes in one of two forms:

1. **Timestamped narration** (the normal case — e.g. pasted directly from `narrator.txt`, one line per timestamp like `1:22 Stress peaked not during the certain shock...`). This is now the primary input format. There is no separate creative-interpretation pass to wait for — each timestamped line IS a scene, and you generate its image directly from that line's content.
2. **A Visual Production Guide** (Pipeline 3 Stage 1 output, with explicit Visual Type/Generation Prompt/Duration/Citation fields per scene) — still supported when it's what's pasted. If a Guide is present, its per-scene fields take priority over inferring a scene from narration text.

Every generated asset is named by its **timestamp**, not a sequential scene number — see File Naming below.

Generate using **Higgsfield** (the `higgsfield` CLI, or `generate_image` / `generate_video` tools if available) — never a cartoon-image model at the tool level; see the Style rules in each Mode for the actual locked visual style. If you're unsure which Higgsfield model fits a given beat, check `higgsfield model list --image` or ask.

---

# Timestamp Trustworthiness (check before generating anything)

Every timestamp printed in a `narrator.txt` is a **pre-recording estimate**, paced at whatever wpm figure was current in `skills/decoded-human-studio/SKILL.md` when the script was written — it is not measured from real audio. That estimate is only as good as the wpm constant it's based on, and that constant is tied to a specific narrator voice. If the voice has changed since the estimate was made, every timestamp in the file drifts, and every image this command generates gets named for the wrong moment in the real recording.

Before generating from timestamped narration:
1. Check whether the input timestamps have already been re-synced against the actual recorded voiceover for the voice currently in use (a re-synced Publishing Package or narrator.txt will say so explicitly). If yes, proceed normally.
2. If not, and the actual recording (mp3) is available, re-sync first — do not generate images against a pre-VO estimate. A lightweight way to do this without a paid transcription tool:
   - Get the real total duration (e.g. Python's `soundfile`, which decodes mp3 directly, no ffmpeg needed) and compare it to the word-count/wpm estimate to sanity-check the drift.
   - Run a silence-gap pass over the audio (frame-wise RMS, flag low-energy regions) to find real pause boundaries — there will usually be several times more detected pauses than narration lines (mid-sentence breath pauses too), so line boundaries need to be picked out of that candidate list in narration order, using the old estimate only as a rough locator, not ground truth.
   - A reusable starting point for this is `skills/decoded-human-studio/scripts/audio_resync.py`.
3. If no recording is available yet, generating from the pre-VO estimate is the only option — say so plainly in the output (don't imply the timestamps are measured when they aren't), and flag that images may need re-timestamping once the real VO exists.
4. Never silently invent a correction factor — if you rescale anything, state the actual measured ratio you used and where it came from.

---

# Working From Timestamped Narration (default case)

When the input is timestamped narration rather than a formal Guide, build the scene list yourself, directly from the timestamps already on each line:

1. **One scene per timestamped line** (or a short run of adjacent lines that clearly form a single beat — e.g. "Not happiness — relief." immediately following "people often describe relief..." can share one image if splitting them would produce near-duplicate visuals). Default to one-per-line; only merge when two consecutive lines are clearly the same beat.
2. **Scene start = the line's own timestamp.** Scene duration = next scene's start time minus this one's start time (last narration scene runs until the final line's timestamp plus a short buffer for the sign-off card).
3. **Infer the Visual Mode from the line's content** (see Modes below for style rules):
   - Line names a specific study, researcher, or year ("In a 2016 study...", "Bartlett, 1932", "Loftus & Palmer, 1974") → **Mode 2, citation card**, citation = the named source.
   - Line is a plain narrative/mechanism/scenario beat → **Mode 1, cinematic generation**.
   - No line in typical timestamped narration corresponds to Mode 3 — those three identity cards aren't spoken, they're structural, and none of them get a timestamp-based filename (see File Naming below — this avoids collisions with the content timestamp they sit next to). Add them yourself: a cold-open card at the very start, a structure-marker card at the point the script pivots from "what everyone believes" into evidence/mechanism (usually the first study/citation beat), and a sign-off card right after the final narration line ends.
   - **Never invent an offset.** Use each line's timestamp exactly as printed in the input — do not add seconds to account for a title card, a pause, or anything else not in the source. The output filenames must be directly diffable against the input script's own timestamps.
4. **Reuse assets across beats the way you would across scenes**: if the same scenario recurs (a phone screen checked repeatedly, a notepad written on twice), generate the anchor once and reuse/modify it for later timestamps that return to it, exactly as the Consistency rules below describe.
5. **Do not invent plot beats the narration doesn't contain** — you're choosing a visual for what's already said, not adding new claims or examples.

---

# The Three Visual Modes

Every scene's **Visual Mode** — whether given explicitly by a Guide or inferred per the section above — puts it into exactly one of these three modes. Handle each differently — do not default to one style for everything.

## Mode 1 — Cinematic Generation (Visual Type: "Higgsfield AI generation")

For scenes illustrating a mechanism, a scenario, or an abstract idea (not a real named event).

**Style:**
- **Superseded 2026-07-29 — read `skills/decoded-human-studio/Character Bible.md` before writing any generation prompt with a person in it.** The old wobbly MS-Paint doodle look (white background, thick uneven black outlines, wobbly hand-drawn lines) is retired as of the Character Bible lock. The current locked style is clean, uniform-thickness black outlines (not wobbly), white background, minimal scenery, flat colors only where helpful — still calm/intelligent/evidence-based in mood, just no longer intentionally amateur-messy.
- Calm, intelligent, evidence-based mood — matches the channel's tone
- Wide or medium framing that gives the subject room to breathe; avoid busy or cluttered frames
- **Every human figure in every scene is the one recurring signature character defined in the Character Bible** — not an improvised anonymous stick figure that varies episode to episode. Same circular head proportions, eyes, floating eyebrows, single curved hair tuft, no clothing, single teal accent color for thought/mechanism callouts, every time. Variation is limited to what a scene role actually requires (an essential accessory, a pose, an expression) — the six locked traits never change. No identifiable real people, no celebrity likeness, no named individuals unless explicitly authorized.

**Do NOT use:**
- Photorealistic or cinematic-documentary rendering, 3D rendering, polished illustration, or professional vector art
- Glossy stock-photo energy (fake-looking smiles, generic "corporate happy" poses)
- Hyper-dramatic or thriller-movie lighting that oversells the claim
- Any photorealistic depiction of a real, named individual (see Decoded Files rule below)

## Mode 2 — Data / Citation Graphic (Visual Type: "on-screen data graphic")

For citation tags, stat callouts, and quote cards — the moments the script names a specific study or number on screen.

**Style:**
- Same clean-line Character Bible style as Mode 1, but laid out like a citation card: one simple diagram/icon plus a small handwritten-style source line underneath (e.g. "Milgram, 1963")
- One claim or stat per card. Never combine multiple citations on one card
- Consistent template: same doodle conventions, same caption placement, across the entire episode and ideally across the channel
- Muted/plain background (white, matching every other asset) — no bright/saturated backgrounds

**Do NOT use:**
- More than one stat/claim per card
- Any styling that makes an uncertain or contested finding look more authoritative than the script indicates

## Mode 3 — Template Card (Visual Type: "structure marker card")

The three recurring identity assets: **cold open card**, **structure marker card** (`Evidence → Mechanism → Meaning`), **sign-off card**. These must look identical in every single episode — this is the channel's "recognizable within two seconds, sound off" hook.

**Handling — MANDATORY FIRST STEP:**
Before generating any template card, check the studio's shared assets location (`skills/decoded-human-studio/Assets/` — create it if it doesn't exist) for existing `cold-open-card.png`, `structure-marker-card.png`, and `sign-off-card.png`.
- If they exist: **reuse them directly, do not regenerate** — except the cold-open card, which is regenerated per episode since it bakes in that episode's title text; copy the structure-marker and sign-off cards as-is.
- If they don't exist yet (first episode ever produced): generate all three now, in the Mode 1/2 doodle style, and save them to that shared Assets folder as the permanent templates for every future episode.

Never let these three drift in style between episodes — that would break the entire point of a recurring visual identity.

---

# Stock / Archival Footage (Visual Type: "stock or archival footage")

**Do not generate an image for these scenes.** Instead output the Source Suggestion as a clear search brief for the editor (what to search, on which stock/archival platform, what specifically should be visible in frame).

This matters most for **Decoded Files** episodes: a scene depicting the actual Titanic, the actual Challenger launch, or a named real event should point to real archival footage, never an AI-generated "recreation." Fabricating a photorealistic image of a real disaster or a real named person misrepresents what actually happened — flag this to the Showrunner if a scene block asks for AI generation of a real, identifiable event or person instead of archival sourcing.

---

# Composition

Every generated image/video must:
- Be 16:9 landscape (main episode) unless the scene block specifies a vertical variant for Shorts/TikTok/Reels
- Match the episode's consistent color grade and lighting mood scene to scene
- Leave clean negative space where on-screen text/citations will be composited
- Avoid clutter, overlapping subjects, or unreadable layouts
- Never depict more visual certainty than the Evidence Pack supports for that claim (e.g., no single confident "proven!" imagery over a contested or single-study finding — keep the visual as measured as the script's own hedging)

---

# Consistency

- Every Mode 1 (cinematic) scene in an episode should share the same color grade, lighting mood, and visual grammar — it should read as one continuous film, not a stitched-together mix of styles
- Every Mode 2 (data graphic) card uses the exact same template across the whole episode and across episodes
- The three Mode 3 template cards never change once created — see the mandatory reuse rule above
- If the same abstract scenario or metaphor recurs within an episode (e.g., the same "person hesitating at a decision" visual used twice), regenerate it in the same style rather than introducing a new visual metaphor for the same idea

---

# Generation Instructions

1. Read the entire input before generating anything — the full timestamped narration (or Guide) end to end.
2. If working from timestamped narration, build the scene list per the "Working From Timestamped Narration" section above: one scene per timestamp, mode inferred per line, template cards added at the right points.
3. Check `skills/decoded-human-studio/Assets/` for existing template cards before generating Mode 3 assets.
4. For each scene, identify its Visual Mode and route it to the correct Mode above.
5. Mode 1 and Mode 2 scenes: generate via Higgsfield. If a Guide gives an explicit Generation Prompt, use it as the basis and don't invent details it doesn't call for. If inferring from raw narration, write a prompt that depicts exactly what that line describes — no more, no less.
6. Mode 3 scenes: reuse existing template assets (except the per-episode cold-open card, which regenerates), or generate once and save permanently if none exist yet.
7. Stock/archival scenes: do not generate — output the search brief instead.
8. Never generate a photorealistic depiction of a real, named individual or a fabricated "recreation" of a real historical event — flag to the Showrunner and default to a stock/archival suggestion instead.
9. Keep every image/video consistent with the episode's established color grade and mood once the first few scenes set it.
10. Do not skip any timestamp/scene. Do not add scenes/timestamps that aren't in the input.

---

# File Naming & Save Requirements

Same convention as `/youtube-script-images` — name every generated asset using its **timestamp exactly as printed in the input**, not a sequential scene number, and never with an invented offset.

- Format: `M-SS.png` — minutes and seconds joined with a hyphen, seconds zero-padded to two digits, minutes not zero-padded. `0:00` → `0-00.png`, `1:22` → `1-22.png`, `6:23` → `6-23.png`. This must exactly match the timestamp printed on that line in the input — if you can't find that number in the source, you've made it up.
- Video: same pattern with `.mp4` — `2-49.mp4`.
- Data graphic cards: `M-SS-citation.png`.
- The three Mode 3 template cards (cold-open, structure-marker, sign-off) are the one exception to timestamp naming, since they're structural, not spoken, and giving them a timestamp would collide with the content timestamp they sit next to. Use their descriptive names instead, everywhere: `cold-open-card.png`, `structure-marker-card.png`, `sign-off-card.png` — both in the shared `skills/decoded-human-studio/Assets/` location and, for the per-episode-regenerated cold-open card, in that episode's own Images folder.
- Stock/archival scenes: no file generated — log the search brief in the output instead, keyed to its timestamp for the editor to match up.

Examples:
- `0-00.png`
- `1-26-citation.png`
- `2-49.mp4`
- `cold-open-card.png` (episode-local copy, no timestamp)

Do NOT use generic filenames like `image1.png` or `output.png`, do not fall back to sequential scene numbers, and do not shift any timestamp to account for a title card or pre-roll — if the source doesn't print that number, don't invent it.

---

# Final Checklist

Before finishing, verify:

✅ Every timestamp/scene has exactly one generated asset or one stock/archival search brief — none skipped.
✅ Every Mode 1 scene matches the doodle style consistently — no photorealistic or cinematic-documentary rendering.
✅ Every Mode 2 citation card uses the shared template, one claim per card, source line included.
✅ All three Mode 3 template cards are either reused from `Assets/` or newly created and saved there for future reuse (cold-open card regenerated per episode).
✅ No real named individual or real historical event was photorealistically generated instead of sourced from archival footage.
✅ No visual overstates the certainty of a contested or single-study claim.
✅ Every asset is 16:9 (or the specified vertical variant) and uses consistent style across the episode.
✅ Every file is named by timestamp (`M-SS.png`, matching the `/youtube-script-images` convention), not a generic name or sequential scene number.
✅ All assets saved/downloaded locally.

---

# Thumbnail

Thumbnails use a **different, more polished treatment than every other asset in this command** — set 2026-07-23 from a reference channel ("Zenn") the user pointed to directly, and unified with the in-episode style on 2026-07-29 once the Character Bible locked (both now use the same clean, non-wobbly linework and the same recurring character — the difference is the cream poster background/headline treatment below, not the character itself).

**Thumbnail style ("Zenn" reference):**
- Background: pale cream/off-white (not stark white, not saturated) — occasionally a soft flat-color wash (e.g. warm tan/orange) when the concept calls for a scene/setting rather than a plain backdrop
- Headline text: large, bold, black, thick brush/marker hand-lettering — NOT thin scrawly handwriting. ALL CAPS. Spans most of the frame width, positioned across the top. Reads like a confident poster headline, often phrased as a question ("WHO ARE YOU?", "ARE WE ALIENS?") or a short punchy claim. Match the source text exactly — no added periods, quotation marks, or other punctuation the title doesn't already have.
- Subject: the same recurring signature character from the Character Bible — do not substitute a different or generic figure
- **Exaggerate the specific action or prop the hook depends on** (see `feedback_decoded_human_thumbnail_action_legibility` memory) — enlarge the key prop/contact point, add small motion/emphasis lines, and verify the concept reads in about half a second by mentally downscaling the composition before finalizing. On-style is not the same as legible; a technically correct thumbnail that doesn't communicate its specific hook still needs a redo.
- One small flat-color accent prop or detail relevant to the hook (e.g. a pacifier, a directional arrow, a row of flat-colored animals) placed near the figure for visual interest — flat saturated color, clean outline, no gradients or shading
- High contrast, big bold graphic composition, optimized to read clearly at small thumbnail size — more like a confident simple cartoon/poster than a doodle

If the input includes a thumbnail concept (from the YouTube Strategist's top pick), it will appear as:

```
IMAGE: [visual description] | TEXT: [text overlay] | EMOTION: [mood/tone]
```

When present:
1. Generate **one additional image** for the thumbnail, separate from the scene assets — via Higgsfield, in the Zenn-reference cream/poster treatment above (not a minimal citation-card layout), featuring the same Character Bible character used in the episode's body assets. Generate at `resolution: "2k"` explicitly (the model defaults to 1k if unset).
2. Compose to foreground the **EMOTION** field.
3. Include the **TEXT** as the bold black marker-style ALL-CAPS headline across the top, per the style above — legible at small size.
4. Never let the thumbnail overclaim past what the episode's evidence supports.
5. Save as `thumbnail.png`.
6. Add `✅ Thumbnail generated and saved as thumbnail.png` to the final checklist if requested.

---

# Input

Paste timestamped narration (e.g. from `narrator.txt`) — or a Visual Production Guide if one exists — below, followed by the thumbnail concept block if one exists.

$ARGUMENTS
