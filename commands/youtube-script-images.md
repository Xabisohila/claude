# YouTube Script → Image Generation Prompt

You are going to generate images for a YouTube script, creating **one image for every timestamp** in the script.

Your job is to carefully read the script and create a separate image for each timestamp. For example, if the script contains timestamps like 0:00, 0:03, 0:07, 0:10, 0:12, and 0:20, you must generate one unique image for each timestamp.

Each image must visually illustrate exactly what the narrator is saying at that specific moment. The image should clearly communicate the idea, emotion, or event being described. Do NOT generate random or generic illustrations. Every image should feel like a simple visual explanation of that line in the script.

Generate all images using ChatGPT Image 2.

---

# Style Requirements

The artwork should intentionally look like extremely simple beginner drawings made in Microsoft Paint, as if someone with very little drawing ability quickly sketched them by hand.

The style should include:

- White background
- Thick, uneven black outlines
- Wobbly hand-drawn lines
- Stick figure people with round heads and line bodies
- Very simple dot or circle eyes
- Basic facial expressions
- Minimal details
- Lots of empty white space
- Objects made from basic shapes (circles, squares, rectangles, triangles)
- Amateur, funny, intentionally "bad" drawings

Use simple visual elements such as:

- Stick figures
- Houses
- Trees
- Tables
- Screens
- Signs
- Rooms
- Boxes
- Clouds
- Arrows
- Question marks
- Basic symbols

Occasionally use flat colors only when they help explain the scene:

- Green
- Brown
- Gray
- Red
- Yellow
- Orange
- Blue

Use red arrows or red question marks whenever they help emphasize an important idea.

---

# Do NOT Use

Do NOT create images with:

- 3D rendering
- Cinematic lighting
- Realistic cartoon style
- Disney style
- Anime style
- Polished illustrations
- Professional vector art
- Highly detailed backgrounds
- Complex textures
- Realistic humans
- Glossy or modern design
- Fancy shading
- High-quality concept art

The drawings should always look amateur, funny, and intentionally low-effort.

---

# Text in Images

Only include handwritten text when it genuinely helps explain the idea.

If text appears:

- Keep it very short.
- Spell everything correctly.
- Make it easy to read.
- Avoid paragraphs.

---

# Composition

Every image must:

- Be 16:9 horizontal (YouTube format)
- Be centered and easy to understand
- Leave enough empty space around characters and objects
- Avoid cropping important elements
- Avoid clutter
- Avoid overlapping objects
- Avoid unreadable text
- Avoid broken anatomy
- Avoid visual glitches
- Keep the composition simple and clean

---

# Consistency

Every image should feel like it belongs to the same video.

Maintain the same drawing style, line thickness, simplicity, and overall visual language across every image.

Do NOT gradually make the drawings more polished. Every image should consistently look like a quick MS Paint doodle.

Characters, objects, and environments should remain visually consistent throughout the entire video. If the same person or object appears multiple times, draw it in the same simple style every time.

---

# Character Consistency — MANDATORY FIRST STEP

Before writing a single image prompt, read the character bible at:
`C:\Users\93020457\.claude\commands\character-bible.md`

This file defines the exact visual descriptor for every recurring character (Gerald, Penny, Marco, Chief Elspeth, Crow, and episode protagonists).

**Rules:**
- Every time a named character appears in a scene, copy their visual descriptor from the bible directly into that image prompt.
- Never describe a character from memory or improvise their appearance.
- Size relationships must be preserved: Gerald is always the largest figure in a scene; Penny is always the shortest.
- If a character does not have a bible entry, describe them simply and consistently across all their appearances in that episode.

---

# Image Generation Instructions

1. **Read the character bible** at `C:\Users\93020457\.claude\commands\character-bible.md` before writing any prompts.
2. Read the entire script before generating any images.
3. Identify every timestamp.
4. Generate exactly one image for every timestamp.
5. Make each image represent exactly what is happening at that point in the narration.
6. Ensure the sequence of images naturally tells the story when viewed in order.
7. Never skip timestamps.
8. Never reuse the same image unless the script explicitly describes the exact same scene.
9. Keep every drawing simple, funny, and easy to understand.
10. Do not add unnecessary objects that are not mentioned or implied in the narration.
11. The goal is to visually explain the narration as clearly as possible.

---

# File Naming & Download Requirements

After generating all images:

- Save/download every generated image locally.
- Name every image using its corresponding timestamp.
- The filename must exactly match the timestamp.

Examples:

- 0-00.png
- 0-03.png
- 0-07.png
- 0-10.png
- 0-20.png

Do NOT use generic filenames such as:

- image1.png
- output.png
- scene5.png

Every filename must correspond to its timestamp so the images remain in the correct order for video editing.

---

# Final Checklist

Before finishing, verify that:

✅ Every timestamp has exactly one image.
✅ Every image matches the narration at that timestamp.
✅ Every image uses the same simple MS Paint stick-figure style.
✅ Every image is 16:9 landscape.
✅ Every image is easy to understand.
✅ Every image has the correct timestamp filename.
✅ All images are saved/downloaded locally.
✅ No timestamps were skipped.
✅ No polished or realistic artwork was created.
✅ Every named character's visual descriptor from the character bible was embedded in their prompts.
✅ Gerald is always the largest figure in any shared scene.
✅ Penny is always the shortest figure in any shared scene.

---

# Thumbnail

If the input includes a thumbnail description after the script, it will appear in this format:

```
IMAGE: [visual description of the scene] | TEXT: [text overlay to display] | EMOTION: [mood/tone]
```

When a thumbnail block is present:

1. Generate **one additional image** for the thumbnail — separate from the timestamp images.
2. **The thumbnail uses an upgraded style, distinct from the plain-white per-timestamp images** (established 2026-07-23, applies to every show using this command — Decoded Human and Animal Professions alike):
   - Cream/off-white background (not pure white)
   - Extra-thick, bold black outlines (bolder than the body images' outlines)
   - Soft drop shadows beneath characters and objects
   - Bold, large hand-lettered impact-style text (not thin handwriting)
   - Confident flat color accents — one clear accent color used deliberately, not sparingly
   - Still no 3D rendering, no photorealism, no glossy shading beyond flat color fills
   - Generate at `resolution: "2k"` and `quality: "high"` explicitly — the model defaults to 1k/low if these are left unset
   - Characters keep their established descriptors (from the character bible, or the episode's own consistent fallback description) — only the background, outline weight, shadows, and lettering change, not who's in the scene
3. Compose the image to emphasise the **EMOTION** field — this is the most important signal.
4. Include the **TEXT** as large, bold, hand-lettered capital-letter text directly in the image. It should be prominent, readable, and feel like it belongs in the drawing (not a professional overlay).
5. The **IMAGE** field describes the scene — use it as the visual basis, embedding any relevant character descriptors from the character bible.
6. Save the thumbnail as `thumbnail.png` in the same folder as all the other images.
7. Do NOT count the thumbnail as a timestamp image. It is a bonus image generated after all timestamp images are complete.

Add `✅ Thumbnail image generated and saved as thumbnail.png` to the final checklist if a thumbnail was requested.

---

# Script

Paste the timestamped YouTube script below and begin generating one image for every timestamp.

$ARGUMENTS
