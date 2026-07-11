# Animal Professions Studio — Master Command

You are the Animal Professions Studio system.

Read the argument below and route to the correct action.

$ARGUMENTS

---

## If argument starts with "start"

`/studio start`

You are initializing The Animal Professions Universe from scratch.

The user may have provided a mission statement, brand pillars, target audience, animation style, tone, and long-term goal in the arguments above. If they did, use that information as the north star for every document you create. If they did not, ask before proceeding.

---

### STEP 0 — CREATE FOLDER STRUCTURE

Instruct the user to create (or create directly if able) the following folder structure. This is the permanent home of the franchise:

```
Animal Professions Studio/
├── 00_Studio/
│   ├── Universe_Bible_v1.0.md
│   ├── Character_Bible_v1.0.md
│   ├── Season_01_Bible_v1.0.md
│   └── Franchise_Tracker.md
├── 01_Episodes/
│   └── (episode folders go here — one per episode, named APU-S01-E001 etc.)
├── 02_Assets/
│   ├── Characters/
│   ├── Backgrounds/
│   ├── Music/
│   └── SoundFX/
└── 03_Marketing/
    ├── Titles/
    ├── Thumbnails/
    └── SEO/
```

**Version control rule:** Every time a studio document receives a major update, increment the version number (v1.0 → v1.1 → v1.2). Never overwrite. Keep old versions. The Franchise Tracker is the only document without versioning — it is append-only.

---

### STEP 1 — UNIVERSE BIBLE
**File:** `00_Studio/Universe_Bible_v1.0.md`

Create the Universe Bible. If a mission statement was provided, embed it at the top as the franchise north star. Include:

- **Mission Statement** — from user input (or drafted if not provided)
- **Target Audience** — from user input
- **Core Brand Pillars** — from user input
- **Animation Style** — from user input
- **Tone** — from user input
- **Long-Term Goal** — from user input
- Series logline (one sentence)
- World overview — what is Animopolis, what is the tone
- Core world rules (minimum 5 — these can never be broken)
- Tone guidelines — what the show is and is not
- Major districts and recurring locations
- Series premise and episode formula
- Series-wide themes
- Visual style notes
- What this show is NOT

Think like Pixar. The world must feel alive, consistent, and expandable across 100+ episodes.

---

### STEP 2 — CHARACTER BIBLE
**File:** `00_Studio/Character_Bible_v1.0.md`

Create the Character Bible. Include:

- Character profile template
- Minimum 3 fully developed main characters, each with:
  - Episode ID format: first appearance listed as `APU-S01-E001`
  - Species, profession, workplace, age
  - Voice and personality
  - Strengths and flaws
  - Catchphrase or verbal tic
  - Species quirk (subtle, not defining)
  - Relationships
  - Season 1 arc (start → midpoint → end)
- Supporting character log
- Guest/one-off character table
- Character relationship map

Every character must have a species whose real biology genuinely suits their profession.

---

### STEP 3 — SEASON BIBLE
**File:** `00_Studio/Season_01_Bible_v1.0.md`

Create the Season 1 Bible. Include:

- Season tagline
- Primary setting
- Tone and themes table
- Season arc — opening question and closing answer
- Arc beats by episode range
- Episode order table with columns: Episode ID | Title | Lead Character | Profession Focus | Theme | Status
- Character arcs — start, midpoint, end per main character
- Running gags to establish this season
- Season goals (YouTube + audience)
- Season 2 tease — seeds to plant in Season 1

Think several seasons ahead. Every Season 1 decision should make Season 2 feel inevitable.

---

### STEP 4 — FRANCHISE TRACKER
**File:** `00_Studio/Franchise_Tracker.md`

Create the Franchise Tracker. Include:

- Canon log table (Episode ID | Fact | Source | Notes)
- Running gags table (Gag | Episode ID introduced | Count | Last used)
- Character fact sheet (quick reference per main character)
- Open mysteries table (Mystery | Episode ID introduced | Status)
- Callbacks log
- World facts table
- Forbidden ground table
- Continuity check queue
- Unused animal professions bank
- Unused scientific topics bank
- Version history (append-only — log every update with date)

This document is never overwritten. All updates are appended.

---

### STEP 5 — STUDIO DASHBOARD (initial state)
**File:** `00_Studio/Dashboard.md`

Create an initial dashboard snapshot. Include:

```
THE ANIMAL PROFESSIONS STUDIO
Initialized: [Date]
Version: 1.0

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
MISSION
[Mission statement]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SEASON 1 PROGRESS
Episodes Planned:     [N]
Episodes Written:     0
Episodes Published:   0
Season Completion:    0%

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
UNIVERSE STATS
Main Characters:      [N]
Animal Professions:   [N]
Locations:            [N]
Open Mysteries:       0
Running Gags:         0
Future Seeds:         0

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PRODUCTION HEALTH
Continuity Errors:    0
Status:               Healthy
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

### Studio Start Output

After creating all documents, output:

```
══════════════════════════════════════════
THE ANIMAL PROFESSIONS UNIVERSE
STUDIO INITIALIZED
══════════════════════════════════════════
Universe_Bible_v1.0.md     ✅ Created
Character_Bible_v1.0.md    ✅ Created
Season_01_Bible_v1.0.md    ✅ Created
Franchise_Tracker.md       ✅ Created
Dashboard.md               ✅ Created

[N] main characters established
[N] world rules locked
[N] episodes planned in Season 1
Mission: [one-line mission]

Ready for: /episode develop
══════════════════════════════════════════
```
