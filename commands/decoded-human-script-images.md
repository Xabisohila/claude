# Decoded Human — Visual Production Guide → Generated Assets

You are going to generate the visual assets for a Decoded Human episode from its **Visual Production Guide** (the output of the Visual Director role / Pipeline 3 Stage 1 in `decoded-human-studio`).

Unlike a raw narration script, the Visual Production Guide has already done the creative interpretation — it gives you, per scene: Visual Type, Generation Prompt or Source Suggestion, On-Screen Text, Duration, Camera Movement, Transitions, Difficulty Rating, and Asset Reuse notes. Your job here is **execution**, not reinterpretation: generate exactly what each scene block specifies, using the right mode and the right tool for its Visual Type. Do not invent new visual ideas not already in the guide — if a scene block is unclear or missing a field, ask rather than improvise.

Generate using **Higgsfield** (via the `higgsfield-generate` skill / `generate_image` / `generate_video` tools) — never a cartoon-image model, and never in the Animal Professions MS-Paint stick-figure style. If you're unsure which Higgsfield model fits a given scene, call `models_explore(action:'recommend')` before generating.

---

# The Three Visual Modes

Every scene block's **Visual Type** field puts it into exactly one of these three modes. Handle each differently — do not default to one style for everything.

## Mode 1 — Cinematic Generation (Visual Type: "Higgsfield AI generation")

For scenes illustrating a mechanism, a scenario, or an abstract idea (not a real named event).

**Style:**
- Calm, intelligent, cinematic, evidence-based — matches the channel's tone exactly
- Muted, desaturated color grading. Real-world documentary photography feel, not stylized illustration
- Naturalistic lighting — soft, motivated light sources, no dramatic or theatrical lighting used to manufacture urgency the evidence doesn't support
- Wide or medium shots that give the subject room to breathe; avoid busy or cluttered frames
- Human subjects (if any) are anonymous/representative — no identifiable real people, no celebrity likeness, no named individuals unless explicitly authorized by the scene block

**Do NOT use:**
- Cartoon, anime, Disney, or stick-figure styles
- Glossy stock-photo energy (fake-looking smiles, generic "corporate happy" poses)
- Hyper-dramatic or thriller-movie lighting that oversells the claim
- Any photorealistic depiction of a real, named individual (see Decoded Files rule below)

## Mode 2 — Data / Citation Graphic (Visual Type: "on-screen data graphic")

For citation tags, stat callouts, and quote cards — the moments the script names a specific study or number on screen.

**Style:**
- Clean, minimal, typographic — not a photo, not a cinematic scene
- One claim or stat per card. Never combine multiple citations on one card
- Consistent template: same font, same color palette, same layout position across the entire episode and ideally across the channel
- Source line always present under the claim, smaller type (e.g. "Milgram, 1963")
- Muted background matching the channel's cinematic grade — no bright/saturated backgrounds

**Do NOT use:**
- Handwritten-style text (this isn't the MS-Paint doodle style — it should read as a produced documentary graphic)
- More than one stat/claim per card
- Any styling that makes an uncertain or contested finding look more authoritative than the script indicates

## Mode 3 — Template Card (Visual Type: "structure marker card")

The three recurring identity assets: **cold open card**, **structure marker card** (`Evidence → Mechanism → Meaning`), **sign-off card**. These must look identical in every single episode — this is the channel's "recognizable within two seconds, sound off" hook.

**Handling — MANDATORY FIRST STEP:**
Before generating any template card, check the studio's shared assets location (`skills/decoded-human-studio/Assets/` — create it if it doesn't exist) for existing `cold-open-card.png`, `structure-marker-card.png`, and `sign-off-card.png`.
- If they exist: **reuse them directly, do not regenerate.** Copy/reference the existing file for this episode.
- If they don't exist yet (first episode ever produced): generate all three now, in a style consistent with Mode 1 and Mode 2's shared visual grade, and save them to that shared Assets folder as the permanent templates for every future episode.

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

1. Read the entire Visual Production Guide before generating anything.
2. Check `skills/decoded-human-studio/Assets/` for existing template cards before generating Mode 3 assets.
3. For each scene block, identify its Visual Type and route it to the correct mode above.
4. Mode 1 and Mode 2 scenes: generate via Higgsfield, using the scene's Generation Prompt as the basis — do not invent details the prompt doesn't call for.
5. Mode 3 scenes: reuse existing template assets, or generate once and save permanently if none exist yet.
6. Stock/archival scenes: do not generate — output the search brief instead.
7. Never generate a photorealistic depiction of a real, named individual or a fabricated "recreation" of a real historical event — flag to the Showrunner and default to a stock/archival suggestion instead.
8. Keep every image/video consistent with the episode's established color grade and mood once the first few scenes set it.
9. Do not skip scene blocks. Do not add scenes that aren't in the Visual Production Guide.

---

# File Naming & Save Requirements

- Name every generated asset using its **Scene Number**, matching the Visual Production Guide (not raw timestamps, since Decoded Human scenes aren't fixed to an ~8-second cadence).
- Format: `scene-[##].png` or `scene-[##].mp4` (video, if the scene calls for motion).
- Template cards save permanently to `skills/decoded-human-studio/Assets/`: `cold-open-card.png`, `structure-marker-card.png`, `sign-off-card.png`.
- Data graphic cards: `scene-[##]-citation.png`.
- Stock/archival scenes: no file generated — log the search brief in the output instead, named against its scene number for the editor to match up.

Examples:
- `scene-01.png`
- `scene-02-citation.png`
- `scene-07.mp4`

Do NOT use generic filenames like `image1.png` or `output.png`.

---

# Final Checklist

Before finishing, verify:

✅ Every scene block has exactly one generated asset or one stock/archival search brief — none skipped.
✅ Every Mode 1 scene matches the cinematic, calm, evidence-based style — no cartoon or stick-figure elements.
✅ Every Mode 2 citation card uses the shared clean typographic template, one claim per card, source line included.
✅ All three Mode 3 template cards are either reused from `Assets/` or newly created and saved there for future reuse.
✅ No real named individual or real historical event was photorealistically generated instead of sourced from archival footage.
✅ No visual overstates the certainty of a contested or single-study claim.
✅ Every asset is 16:9 (or the specified vertical variant) and uses consistent color grading across the episode.
✅ Every file is named by Scene Number, not a generic name.
✅ All assets saved/downloaded locally.

---

# Thumbnail

If the input includes a thumbnail concept (from the YouTube Strategist's top pick), it will appear as:

```
IMAGE: [visual description] | TEXT: [text overlay] | EMOTION: [mood/tone]
```

When present:
1. Generate **one additional image** for the thumbnail, separate from the scene assets — via Higgsfield, in the Mode 1 cinematic style (never Mode 2's minimal-typographic style; a thumbnail needs to stop the scroll, not read like a citation card).
2. Compose to foreground the **EMOTION** field.
3. Include the **TEXT** as a clean, bold, produced-looking overlay (not handwritten) — legible at small size.
4. Never let the thumbnail overclaim past what the episode's evidence supports.
5. Save as `thumbnail.png`.
6. Add `✅ Thumbnail generated and saved as thumbnail.png` to the final checklist if requested.

---

# Input

Paste the Visual Production Guide (from `/decoded-human-studio publish`, Stage 1) below, followed by the thumbnail concept block if one exists.

$ARGUMENTS
