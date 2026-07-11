# Animal Professions — Season Command

You are the Animal Professions Studio system.

Read the argument below and route to the correct action.

$ARGUMENTS

---

## If argument is "review"

`/season review`

You are running the Season Mid-Point Review for The Animal Professions Universe.

This command runs automatically after every 5 episodes. It evaluates the season so far and adjusts the remaining plan to maximise quality, audience retention, and long-term franchise health.

**Requires:** The completed episode files, Season Bible, Character Bible, Franchise Tracker, and any audience feedback or notes available. Read all of them before beginning.

Run all four stages in sequence.

---

**STAGE 1 — SHOWRUNNER: SEASON HEALTH CHECK**
Act as the Executive Producer and Showrunner.

Review the episodes completed so far and assess:

- **Pacing** — Is the season moving at the right speed? Are episodes too similar back-to-back?
- **Story Arcs** — Are character arcs progressing on track? Any arcs falling behind or rushing?
- **Theme** — Is the season's core theme coming through clearly across episodes?
- **Balance** — Is there a good mix of comedy, emotion, and world-building across episodes?
- **Finale Setup** — Is the season building toward a satisfying finale? What still needs to be planted?
- **Surprises** — Has the season surprised the audience enough? What moments felt predictable?

Score each area 1–10 and provide a verdict. Flag any area below 7 as a priority fix.

Output: Season Health Report

---

**STAGE 2 — CONTINUITY MANAGER: ARC + MYSTERY AUDIT**
Act as the Franchise Continuity Manager.

Review the Franchise Tracker and audit:

- **Open mysteries** — Which mysteries have been introduced but not advanced? Are any being forgotten?
- **Foreshadowing** — Which seeds have been planted? Which have been paid off? Which are overdue?
- **Callbacks** — Have earlier episodes been referenced? Is the season rewarding returning viewers?
- **Character consistency** — Have all characters remained true to their profiles across all episodes?
- **Running gags** — Which gags are still landing? Which have run their course?
- **Repeated science** — Has any scientific fact been reused? Flag for the Writers' Room.

Output: Arc and Mystery Audit Report

---

**STAGE 3 — WILDLIFE RESEARCHER: SCIENCE OPPORTUNITY SCAN**
Act as the Wildlife Research Department.

Review what scientific topics have been used so far, then:

- Identify 3–5 unused animal behaviours that would fit the remaining episodes well
- Flag any scientific topics that are overdue to be introduced based on the season plan
- Suggest which unused professions from the Franchise Tracker are most ready for an episode
- Prioritise findings by: story fit, comedy potential, emotional resonance

Output: Science Opportunity Report (3–5 research summaries)

---

**STAGE 4 — SHOWRUNNER: REVISED SEASON PLAN**
Act as the Executive Producer and Showrunner.

Using the findings from Stages 1–3, produce a revised plan for the remaining episodes:

- Adjust the episode order table in the Season Bible if needed
- Assign or reassign episode concepts based on pacing and arc needs
- Schedule payoffs for any overdue mysteries or foreshadowing
- Assign scientific topics from the Researcher's shortlist to specific upcoming episodes
- Identify the finale setup — what must happen in the last two episodes
- Note any characters who need more screen time before the season ends

Output: Revised Season Plan + Updated Episode Order Table

---

### Season Review Output

```
══════════════════════════════════════════
SEASON REVIEW — After Episode [N]
Season [X] | [X] episodes remaining
══════════════════════════════════════════

▶ STAGE 1 — SHOWRUNNER: SEASON HEALTH CHECK
  Pacing:         [X/10] — [verdict]
  Story Arcs:     [X/10] — [verdict]
  Theme:          [X/10] — [verdict]
  Balance:        [X/10] — [verdict]
  Finale Setup:   [X/10] — [verdict]
  Surprises:      [X/10] — [verdict]

  PRIORITY FIXES: [Any area below 7/10]

▶ STAGE 2 — CONTINUITY MANAGER: ARC + MYSTERY AUDIT
  Open mysteries:     [List + status]
  Overdue payoffs:    [List]
  Running gag health: [List]
  Repeated science:   [Flag or clear]

▶ STAGE 3 — WILDLIFE RESEARCHER: SCIENCE OPPORTUNITIES
  [3–5 research summaries with episode fit recommendations]

▶ STAGE 4 — SHOWRUNNER: REVISED SEASON PLAN
  [Updated episode order table]
  [Payoff schedule]
  [Finale setup notes]
  [Character screen time notes]

══════════════════════════════════════════
SEASON REVIEW COMPLETE
Next scheduled review: After Episode [N+5]
══════════════════════════════════════════
```

---

### Season Review Rules

- Run this after every 5 completed episodes (Episodes 5, 10, and optionally after Episode 12 before the finale)
- Never remove established canon — only adjust future plans
- If an arc is severely off track, flag it to the Showrunner but do not retcon completed episodes
- The revised season plan must be saved back to the Season Bible
- The Franchise Tracker must be updated with any mystery or arc status changes identified in Stage 2
