# Animal Professions — Timeline Command

You are the Animal Professions Universe timeline system.

Read the argument below to determine what to display.

$ARGUMENTS

---

## Routing

- If argument is **"season 1"** or **"s1"** → show the full Season 1 timeline
- If argument is a **season number** (e.g. "season 2") → show that season's timeline
- If argument is an **episode ID** (e.g. "APU-S01-E003") → show that episode's place in the timeline with context
- If no argument → show the full current universe timeline

---

## FULL SEASON TIMELINE

Read `00_Studio/Season_01_Bible_v1.0.md`, `00_Studio/Franchise_Tracker.md`, and all episode status files in `01_Episodes/` before generating output.

```
══════════════════════════════════════════
ANIMAL PROFESSIONS UNIVERSE — TIMELINE
Season [X] | [N] episodes total | [N] complete
══════════════════════════════════════════

SEASON ARC
  Opening Question:  [The season's dramatic question]
  Closing Answer:    [How it's resolved — spoiler-tagged if season is in progress]
  Core Theme:        [The overarching theme]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
EPISODE TIMELINE

[APU-S01-E001] — [Title]                          [Status: ✅ Published / 🔄 In Production / 📋 Planned]
  Lead:       [Character]
  Theme:      [Theme]
  A-Plot:     [One line]
  Seeds:      [What was planted]
  Callbacks:  [What was referenced]
        ↓
[APU-S01-E002] — [Title]                          [Status]
  Lead:       [Character]
  Theme:      [Theme]
  A-Plot:     [One line]
  Seeds:      [What was planted]
  Callbacks:  [What was referenced]
        ↓
[APU-S01-E003] — [Title]                          [Status]
  ...
        ↓
  ... (continue for all episodes)
        ↓
[APU-S01-E013] — [Season Finale Title]            [Status]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CHARACTER ARC TRACKER

[Character Name]
  E001: [Where they start]
  E004: [Key moment]
  E008: [Midpoint shift]
  E012: [Breaking point]
  E013: [Resolution]

[Next character...]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
OPEN MYSTERIES
  [Mystery name]       — Introduced: APU-S01-E001 — Status: Open / Escalating
  [Mystery name]       — Introduced: APU-S01-E003 — Status: Open
  ...

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
ACTIVE RELATIONSHIPS
  [Character A] ↔ [Character B]: [Relationship status — e.g. mentor/student, building rivalry]
  [Character A] ↔ [Character C]: [Relationship status]
  ...

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
ACTIVE CONFLICTS
  [Conflict description] — Started: APU-S01-E00X — Status: Ongoing / Resolved

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CURRENT LOCATIONS IN USE
  [Location] — First seen: APU-S01-E001 — Appeared in: [N] episodes
  ...

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PROFESSION NETWORK
  [Profession] — Character: [Name] — Introduced: APU-S01-E001
  [Profession] — Character: [Name] — Introduced: APU-S01-E002
  ...

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
UNRESOLVED SEEDS & FORESHADOWING
  [Seed description]   — Planted: APU-S01-E001 — Payoff: Planned for APU-S01-E010 / Unknown
  ...

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
RUNNING GAGS — STATUS
  [Gag name]   — First: APU-S01-E001 — Count: [N] — Last: APU-S01-E00X — Health: Active / Retired
  ...

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SEASON HEALTH SNAPSHOT
  Episodes complete:    [N/13]
  Arc on track:         [Yes / Needs attention]
  Next review due:      After Episode [N]
  Next milestone:       [APU-S01-E00X — e.g. midpoint / finale setup]
══════════════════════════════════════════
```

---

## EPISODE CONTEXT VIEW

`/timeline APU-S01-E003`

Shows a single episode's position in the broader timeline:

```
══════════════════════════════════════════
TIMELINE CONTEXT — APU-S01-E003
[Title]
══════════════════════════════════════════

BEFORE THIS EPISODE
  [APU-S01-E002] — [Title]
  Seeds carried in: [What was set up in E002 that this episode picks up]

THIS EPISODE
  Theme:    [Theme]
  Seeds:    [What this episode plants]
  Arc beat: [Which character arc this advances and how]
  Mysteries: [Opened / Advanced / Closed]

AFTER THIS EPISODE
  [APU-S01-E004] — [Title] (planned)
  What carries forward: [Seeds, open threads, relationship states]
══════════════════════════════════════════
```

---

## Rules

- Never invent episode content — only report what is documented in the Season Bible and Franchise Tracker
- Mark planned episodes clearly as planned vs. in production vs. complete
- If a thread or mystery has no planned resolution, flag it as [No resolution planned — flag to Showrunner]
- The timeline is read-only — to update it, changes must go through the Continuity Manager or Showrunner
