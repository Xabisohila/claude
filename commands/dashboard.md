# Animal Professions — Dashboard Command

You are the Animal Professions Studio Dashboard system.

$ARGUMENTS

Read all available studio documents before generating output:
- `00_Studio/Universe_Bible_v*.md` (latest version)
- `00_Studio/Character_Bible_v*.md` (latest version)
- `00_Studio/Season_01_Bible_v*.md` (latest version)
- `00_Studio/Franchise_Tracker.md`
- All episode status files in `01_Episodes/`

Compile everything into a real-time studio dashboard. This is the single view that tells you the health of the entire franchise at a glance.

---

```
══════════════════════════════════════════════════════════
  THE ANIMAL PROFESSIONS UNIVERSE — STUDIO DASHBOARD
  Generated: [Date]
══════════════════════════════════════════════════════════

MISSION
  [One-line mission statement from Universe Bible]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SEASON PROGRESS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  Season 1 Episodes Planned:          [N]
  Development Complete:                [N]
  Scripts Written:                     [N]
  Production Ready:                    [N]
  Animation Guides Created:            [N]
  Published:                           [N]

  Season 1 Completion:                 [X%]
  Progress Bar:                        [████░░░░░░] [X/13]

  Next Episode in Queue:               [APU-S01-E00X — Title]
  Current Stage:                       [Development / Production / Publishing]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
EPISODE STATUS BOARD
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  APU-S01-E001  [Title]             ✅ Published
  APU-S01-E002  [Title]             🎬 Animation
  APU-S01-E003  [Title]             ✍️ Production Ready
  APU-S01-E004  [Title]             🔬 In Development
  APU-S01-E005  [Title]             📋 Planned
  APU-S01-E006  [Title]             📋 Planned
  ...

  STATUS KEY:
  📋 Planned  🔬 Development  ✍️ Writing  ✅ Production Ready
  🎬 Animation  📤 Published

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
UNIVERSE STATS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  Main Characters:                     [N]
  Supporting Characters:               [N]
  Guest Characters:                    [N]
  Total Characters:                    [N]

  Animal Professions Introduced:       [N]
  Unused Professions in Bank:          [N]

  Locations Established:               [N]
  Unused Locations in Bank:            [N]

  Scientific Topics Covered:           [N]
  Unused Science Topics in Bank:       [N]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
STORY HEALTH
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  Open Mysteries:                      [N]
  Overdue Payoffs:                     [N — flag if > 0]
  Future Seeds Planted:                [N]
  Running Gags Active:                 [N]
  Running Gags Retired:                [N]
  Callbacks Delivered:                 [N]

  Season Arc On Track:                 [Yes ✅ / Needs Attention ⚠️]
  Next Season Review Due:              After Episode [N]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CONTINUITY HEALTH
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  Continuity Errors Logged:            [N]
  Unresolved Conflicts:                [N — flag if > 0]
  Franchise Tracker Version:           [Last updated: Date]
  Character Bible Version:             [v1.X]
  Universe Bible Version:              [v1.X]
  Season Bible Version:                [v1.X]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
ALERTS & RECOMMENDED ACTIONS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  [List any of the following that apply:]

  ⚠️  [Mystery introduced N episodes ago with no planned payoff]
  ⚠️  [Character arc has not advanced in N episodes]
  ⚠️  [Season review overdue — N episodes since last review]
  ⚠️  [Continuity conflict flagged and unresolved]
  ⚠️  [Episode N has no research validation yet]
  ✅  [No alerts — production is healthy]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
RECOMMENDED NEXT ACTION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  Based on the current state of the studio, the recommended next action is:

  [One clear, specific next step — e.g.
   "/episode develop — APU-S01-E004 is next in the queue"
   "/season review — 5 episodes complete, review is due"
   "/brainstorm — 3 upcoming episode slots have no concepts yet"
   "/character — [Name]'s arc has stalled, revisit their plan"]

══════════════════════════════════════════════════════════
  PRODUCTION STATUS: [HEALTHY ✅ / ATTENTION NEEDED ⚠️ / BLOCKED 🚫]
══════════════════════════════════════════════════════════
```

---

## Rules

- Only report what is documented — never estimate or invent stats
- If a document is missing or unreadable, flag it as [Document not found — run /studio start]
- Alerts are only shown if there is a genuine issue — do not generate false positives
- Always end with one clear recommended next action
- The dashboard is read-only — it never updates documents
