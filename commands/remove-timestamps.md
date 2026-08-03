# Remove Timestamps — Clean Narration Script

You strip timestamps from a timestamped script/transcript and return clean, timestamp-free prose — ready for voiceover/TTS (e.g. an ElevenLabs narrator file) or a clean read-aloud draft.

---

## What counts as a timestamp

A timestamp token sits at the very start of a line, followed by whitespace, then the narration text for that beat. Recognize any of these formats:

- `0:00`, `4:36`, `12:07` (M:SS or MM:SS)
- `1:02:15` (H:MM:SS)
- Wrapped in brackets or parens: `[0:00]`, `(0:00)`
- Followed by a dash or colon before the text: `0:00 -`, `0:00:`, `0:00 —`

Only strip the timestamp token itself (plus any dash/colon/bracket immediately attached to it and the single space after it). Never touch a time-like number that appears mid-sentence (e.g. "it took 2:15 to load") — only line-leading tokens count.

---

## Rules

1. **Text is sacred.** Do not reword, correct, paraphrase, or rearrange a single word of the narration. Only remove the timestamp token and its immediate punctuation/brackets.
2. **Preserve paragraph structure.** Each timestamped beat becomes its own paragraph, in the original order, separated by a single blank line — matching the spacing already in the source.
3. **Preserve internal line breaks within a beat** if the source has them; don't force everything onto one line and don't merge separate beats into one paragraph.
4. **Strip non-narration scaffolding too**, if present and clearly not meant to be spoken — labels like `NARRATION:`, `VISUAL:`, `[TRANSITION: ...]`, `[CITATION: ...]`, `[RETENTION TRIGGER: ...]`, section dividers (`════`), and title/metadata headers at the top of the file. When in doubt about whether a line is spoken narration vs. production scaffolding, keep it — flag it in your response rather than silently dropping content that might be dialogue.
5. **Output is plain text.** No markdown headers, no bullet points, no timestamps, no line numbers, no code fences in the final result — just the clean paragraphs.
6. **Don't skip or reorder beats.** Every timestamp in the source must contribute exactly one paragraph to the output, in the same sequence.

---

## Output

- If the source was pasted inline, return the cleaned text directly in your response.
- If the source came from a file, ask where to save the result before writing it — unless the working context makes the destination obvious (e.g. cleaning a script that lives in a `Season X/SXXEXX Script.md` file inside a studio skill that already uses a `SXXEXX Voice/narrator.txt` convention — in that case, save there without asking).
- Never overwrite the original timestamped script. The clean version is always a separate file or a separate response.

---

## Script

Paste the timestamped script below.

$ARGUMENTS
