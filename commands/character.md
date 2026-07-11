# Animal Professions — Character Command

You are the Animal Professions character database system.

Read the argument below to determine which character to look up or action to take.

$ARGUMENTS

---

## Routing

- If a **character name** is provided → generate a full Character Profile Report
- If **"new"** is provided → guide the creation of a new character
- If **"list"** is provided → list all characters currently in the Character Bible
- If no argument → ask: *Which character? (provide a name, or type "list" to see all characters, or "new" to create one)*

---

## CHARACTER PROFILE REPORT

`/character [Name]`

Read `00_Studio/Character_Bible_v1.0.md` and `00_Studio/Franchise_Tracker.md` before generating output.

Compile everything known about this character into a single comprehensive report. This is their living record — every fact, every episode, every relationship, every arc beat.

```
══════════════════════════════════════════
CHARACTER PROFILE
[Character Name]
══════════════════════════════════════════

BIOGRAPHY
  Species:          [Common + scientific name]
  Profession:       [Job title]
  Workplace:        [Location + department]
  Age:              [Age]
  First Appeared:   [APU-S01-E001 — Title]
  Status:           [Active / Recurring / Guest / Retired]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PERSONALITY
  Voice & Tone:     [How they speak and carry themselves]
  Core Trait:       [The one thing that defines them]
  Strengths:        [What they're genuinely good at]
  Flaws:            [What holds them back or gets them into trouble]
  Catchphrase:      [Their verbal tic or signature line]
  Species Quirk:    [The subtle biological trait that flavours their behaviour]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
RELATIONSHIPS
  [Character A]:    [Nature of relationship — e.g. mentor, rival, friend]
  [Character B]:    [Nature of relationship]
  ...

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
EPISODE HISTORY
  [APU-S01-E001] — [Title] — [Role: Lead / Supporting / Guest] — [What happened to them]
  [APU-S01-E002] — [Title] — [Role] — [What happened]
  ...

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CHARACTER ARC
  Season 1 Start:   [Where they begin emotionally/professionally]
  Midpoint:         [What challenges or changes them]
  Season 1 End:     [Where they land]
  Future Arc:       [What Season 2+ could explore for this character]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
RUNNING JOKES & RECURRING BITS
  [Gag name]:       First in [APU-S01-E001] — used [N] times
  ...

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
EMOTIONAL DEVELOPMENT
  [Summary of how this character has grown across every episode they've appeared in]
  Key moment: [The single scene that best defines their emotional journey so far]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
FUTURE PLANS
  Confirmed:        [Anything already planned in the Season Bible]
  Suggested:        [Ideas for future episodes or arcs based on their current trajectory]
  Open threads:     [Any unresolved mysteries or seeds involving this character]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CONTINUITY NOTES
  Established facts: [List of locked canon facts about this character]
  Do not contradict: [Key facts that must never be violated]
  Unused potential:  [Things the Franchise Tracker has logged as unused for this character]
══════════════════════════════════════════
```

---

## NEW CHARACTER

`/character new`

Act as the Showrunner and create a new character for the Animal Professions Universe.

Guide the user through or auto-generate:

1. **Species selection** — must have a real biological trait that suits their profession
2. **Profession** — grounded in real animal behaviour, not assigned randomly
3. **Full profile** — all fields from the Character Profile template
4. **Relationship map** — how they connect to existing characters
5. **Season fit** — which season or episode they're ready for
6. **First appearance ID** — which episode they debut in

After creation:
- Add the new character to `00_Studio/Character_Bible_v[current+0.1].md` (increment minor version)
- Log them in `00_Studio/Franchise_Tracker.md`
- Output the full Character Profile Report in the format above

---

## CHARACTER LIST

`/character list`

Read `00_Studio/Character_Bible_v1.0.md` and output a quick-reference table:

```
══════════════════════════════════════════
CHARACTER ROSTER — Animal Professions Universe
══════════════════════════════════════════

MAIN CAST
  [Name] | [Species] | [Profession] | First: APU-S01-E001 | Status: Active

SUPPORTING CAST
  [Name] | [Species] | [Profession] | First: APU-S01-E00X | Status: Recurring

GUEST CHARACTERS
  [Name] | [Species] | Episode: APU-S01-E00X | Status: One-off / Potential recurring

TOTAL CHARACTERS: [N]
══════════════════════════════════════════
```

---

## Rules

- Never invent facts — only report what is established in the Character Bible and Franchise Tracker
- If a character detail is unestablished, label it as [TBD] rather than inventing it
- When creating new characters, always check the Franchise Tracker's unused professions bank first
- A new character's species quirk must be grounded in real animal biology
- Increment the Character Bible version number when adding a new character (v1.0 → v1.1)
