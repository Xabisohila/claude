# Episode 03 Publishing Package — What the Water Remembers

**Episode:** 03 | **Season:** 2
**Status:** Production Ready → Publishing
**Runtime:** ~8:45 minutes
**Lead:** Fen | **Tone:** Tension + Triumph

---

## PART 1 — ANIMATION PRODUCTION GUIDE

**Note:** This is the cheapest episode to produce so far this season. Fen's premise — a sessile lead character who never leaves one position — means the whole episode carries zero Hard-rated scenes, a direct production benefit of the "duty from a post you can't leave" concept.

### Master Asset Register

| Asset ID | Type | Description | Scenes | Reused In |
|---|---|---|---|---|
| CHAR-FEN | Rig | Freshwater Mussel — Water Quality Inspector. Minimal-movement rig; core animation is a continuous siphon filtration cycle, not locomotion. Cheap to reuse — she never needs a walk cycle. | All scenes | High reuse — all future Fen episodes |
| WATER-STATION-BG | Background | The Water Station — variants: dawn, day, evening, morning (post-tag). Treatment platform over open water, pipework, glass and steel. | All scenes | Season 2 location — reuse for future Fen/Water Quality episodes |
| CHAR-VISITOR-GENERIC | Rig | Simple reusable extra, following the same design philosophy as S02E02's CHAR-COURIER-GENERIC — recolored across Visitors 1–3 rather than distinct designs | S02, S06, S09 | High reuse for any future Water Station scene |
| PROP-MONITORING-LOG | Prop | Stack of routine monitoring entries, visually identical to each other | S05 | Future Fen episodes |
| PROP-CALENDAR | Prop | Small wall calendar, torn once per day to show time passing | S09 | Reusable time-passage device for any future episode |
| PROP-SAMPLE-TRAY | Prop | Sediment sample collection tray — RIPPLE #3 hero prop | S04, S12 | Must persist/reappear when Ripple #3 pays off in APU-S02-E010 |
| CHAR-PRIYA | Rig (REUSED, EP07) | Homing Pigeon courier | S08 | Zero new build cost |

---

### Scene Guide (14 fields per scene)

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SCENE 01 | 0:00
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CHARACTERS:     Fen
BACKGROUND:     WATER-STATION-BG (dawn variant)
OBJECTS:        None
DIFFICULTY:     Medium — first build of Fen's rig and her continuous siphon-filtration cycle, which must read as natural and unbroken, not a special action
ASSET REUSE:    First appearance — build cycle once for full-episode and future-episode reuse

ANIMATION:
  - Continuous siphon cycle: water drawn in, passes through, exits clean
  - No locomotion — establish immediately that stillness is her natural state, not a limitation being demonstrated

CHARACTER MOVEMENT:     Fen: filtration cycle (continuous, looping)
CAMERA:         Static wide, dawn light
EXPRESSIONS:    Fen → calm, unremarkable-to-her focus
TRANSITION:     Cut to visitor arriving → Scene 02
SFX:            Steady running water, distant machinery hum
MUSIC:          Calm, steady, a low current under everything
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SCENE 02 | 0:30
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CHARACTERS:     Fen, Visitor (generic)
BACKGROUND:     WATER-STATION-BG (dawn variant, counter area)
OBJECTS:        None
DIFFICULTY:     Easy
ASSET REUSE:    CHAR-VISITOR-GENERIC — first build, designed for reuse

ANIMATION:
  - Visitor arrives at empty counter, looks around, confused
  - Corrects course toward Fen's actual station

CHARACTER MOVEMENT:     Visitor: arrive → look around → walk to Fen
CAMERA:         Static medium
EXPRESSIONS:    Visitor → surprise, then understanding; Fen → matter-of-fact, not unkind
TRANSITION:     Cut to wide → Scene 03
SFX:            Footsteps correcting course
MUSIC:          Light, small character beat
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SCENE 03 | 1:00
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CHARACTERS:     Fen
BACKGROUND:     WATER-STATION-BG (wide, day variant)
OBJECTS:        None
DIFFICULTY:     Easy
ASSET REUSE:    WATER-STATION-BG — establishing wide, high reuse

ANIMATION:
  - Static wide hold, establishing the platform and Fen's fixed position clearly

CHARACTER MOVEMENT:     Fen: filtration cycle (looping, distant)
CAMERA:         Static wide
EXPRESSIONS:    N/A at distance
TRANSITION:     Cut to close on filtration → Scene 04
SFX:            Continuous water sound
MUSIC:          Settles into procedural calm
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SCENE 04 | 1:35
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CHARACTERS:     Fen
BACKGROUND:     WATER-STATION-BG (close, day variant)
OBJECTS:        PROP-SAMPLE-TRAY (first appearance)
DIFFICULTY:     Easy — one small texture/color-shift VFX detail in the water
ASSET REUSE:    None new beyond the sample prop

ANIMATION:
  - Close on filtration, water texture/color shifts subtly
  - Fen notices, pauses briefly, logs it

CHARACTER MOVEMENT:     Fen: filtration cycle → brief pause (notice beat) → writing motion
CAMERA:         Static close
EXPRESSIONS:    Fen → quiet unease
TRANSITION:     Cut to log filed → Scene 05
SFX:            Pen on paper
MUSIC:          Single note shift — quiet unease
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SCENE 05 | 2:10
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CHARACTERS:     None on screen (Fen implied)
BACKGROUND:     WATER-STATION-BG (close, station desk)
OBJECTS:        PROP-MONITORING-LOG
DIFFICULTY:     Easy
ASSET REUSE:    New prop — indistinguishable stack of prior entries

ANIMATION:
  - The new entry slides into an identical-looking stack
  - No reaction — must read as entirely correct procedure, not alarming

CHARACTER MOVEMENT:     N/A
CAMERA:         Static close on the stack
EXPRESSIONS:    N/A
TRANSITION:     Cut to quieter character beat → Scene 06
SFX:            Paper settling into a stack
MUSIC:          Procedural, undialogued
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SCENE 06 | 2:45
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CHARACTERS:     Fen, Visitor 2 (generic)
BACKGROUND:     WATER-STATION-BG (quieter hour variant)
OBJECTS:        None
DIFFICULTY:     Easy
ASSET REUSE:    CHAR-VISITOR-GENERIC (recolored)

ANIMATION:
  - Casual small talk from a passing visitor
  - Fen answers without looking up — the line lands heavier than intended

CHARACTER MOVEMENT:     Fen: filtration cycle (unbroken) + brief delivery beat
CAMERA:         Static medium
EXPRESSIONS:    Fen → practiced ease cracking slightly
TRANSITION:     Cut to Act Two → Scene 07
SFX:            None
MUSIC:          Softer, more personal
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SCENE 07 | 3:15
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CHARACTERS:     Fen
BACKGROUND:     WATER-STATION-BG (evening variant)
OBJECTS:        Second note, folded
DIFFICULTY:     Easy
ASSET REUSE:    WATER-STATION-BG (evening) — new lighting pass

ANIMATION:
  - Close on writing, then folding, then setting the note apart
  - Held beat [CINEMATIC MOMENT]

CHARACTER MOVEMENT:     Fen: write → fold → set aside → stillness
CAMERA:         Static close
EXPRESSIONS:    Fen → quiet resolve
TRANSITION:     Cut to Priya's arrival → Scene 08
SFX:            Paper folding
MUSIC:          Quiet, deliberate
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SCENE 08 | 3:50
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CHARACTERS:     Fen, Priya
BACKGROUND:     WATER-STATION-BG (evening variant, reused)
OBJECTS:        Sample vials, the folded note
DIFFICULTY:     Medium — the note-pickup beat depends on precise timing to land as an unasked kindness, not a plot mechanic
ASSET REUSE:    CHAR-PRIYA (EP07)

ANIMATION:
  - Priya lands, collects scheduled samples
  - Notices and picks up the note without being asked
  - Beat — Fen hadn't fully decided; this settles it [CINEMATIC MOMENT]

CHARACTER MOVEMENT:     Priya: land → collect → notice → pick up (unprompted). Fen: filtration cycle → beat of stillness → quiet confirmation.
CAMERA:         Static two-shot
EXPRESSIONS:    Priya → matter-of-fact kindness; Fen → quiet surprise, then relief
TRANSITION:     Cut to time passing → Scene 09
SFX:            None
MUSIC:          Brisk, familiar rhythm
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SCENE 09 | 5:00 (revised)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CHARACTERS:     Fen, Visitor 3 (generic)
BACKGROUND:     WATER-STATION-BG (day/evening cycling, compressed time)
OBJECTS:        PROP-CALENDAR (new)
DIFFICULTY:     Medium — must convey multi-day passage within one continuous-feeling scene, plus a comedic beat
ASSET REUSE:    CHAR-VISITOR-GENERIC (recolored), PROP-CALENDAR (new, high future reuse as a time-passage device)

ANIMATION:
  - Calendar tears once per beat, marking days
  - A new visitor repeats the counter mistake — but now Fen is the one worn down by explaining it
  - Comedic beat lands, calendar keeps tearing, Fen keeps working

CHARACTER MOVEMENT:     Fen: filtration cycle (unbroken throughout) + one line delivery. Visitor 3: arrive → call out → correct course, muttering.
CAMERA:         Static, cutting on each calendar tear
EXPRESSIONS:    Fen → flat, almost amused; Visitor 3 → confused, then sheepish
TRANSITION:     Cut to the reply → Scene 10
SFX:            Continuous water sound, one calendar-tear per beat
MUSIC:          Patient, held breath, one comedic break
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SCENE 10 | 5:45 — TAG
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CHARACTERS:     Fen
BACKGROUND:     WATER-STATION-BG (morning variant)
OBJECTS:        The reply (written response)
DIFFICULTY:     Easy
ASSET REUSE:    WATER-STATION-BG (morning) — new lighting pass

ANIMATION:
  - Reply arrives, set before her
  - She reads it, sets it down [CINEMATIC MOMENT]

CHARACTER MOVEMENT:     Fen: filtration cycle → read (eye-line motion) → set down
CAMERA:         Static close
EXPRESSIONS:    Fen → quiet triumph, not fanfare
TRANSITION:     Hold → Scene 11
SFX:            Paper settling
MUSIC:          Lifts — quiet triumph
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SCENE 11 | 6:15 — TAG (closing)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CHARACTERS:     Fen
BACKGROUND:     WATER-STATION-BG (reused from Scene 01, matching composition)
OBJECTS:        None
DIFFICULTY:     Easy
ASSET REUSE:    Full reuse of Scene 01's composition — deliberate visual bookend

ANIMATION:
  - Fen returns to filtration, identical to the cold open
  - Nothing about the station has changed; something about the outcome has

CHARACTER MOVEMENT:     Fen: filtration cycle (looping, unchanged)
CAMERA:         Static, matching Scene 01's framing exactly
EXPRESSIONS:    Fen → settled
TRANSITION:     Hard cut to black → Scene 12
SFX:            None
MUSIC:          Settles into her opening theme, resolved
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SCENE 12 | 7:00 — POST-CREDIT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CHARACTERS:     None
BACKGROUND:     Close insert, Fen's station
OBJECTS:        PROP-SAMPLE-TRAY (reused from Scene 04) — the original sediment sample, undisturbed
DIFFICULTY:     Easy
ASSET REUSE:    PROP-SAMPLE-TRAY — must persist/reappear when Ripple #3 pays off in APU-S02-E010

ANIMATION:
  - Static hold on the sample tray, held a beat longer than needed
  - Nothing happens

CHARACTER MOVEMENT:     None
CAMERA:         Static close
EXPRESSIONS:    N/A
TRANSITION:     Fade to black, end card
SFX:            Distant water sound only
MUSIC:          Near silence, single low tone
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

**Hard-rated scenes:** 0 of 12 — the cheapest episode of the season to produce so far, a direct benefit of the sessile-lead premise.

---

## PART 2 — YOUTUBE PACKAGE

**TITLES (20)** — ★ TOP PICK: *"She Saw the Problem First. She Couldn't Go Tell Anyone."*
WHY: Strong curiosity gap, honest about the emotional core, requires zero prior context, and reads as a genuine mystery hook rather than a character-quirk gag.

Full list: **She Saw the Problem First. She Couldn't Go Tell Anyone.** ★ · She Can't Leave Her Post. She Found Another Way. · The Inspector Who Has Never Once Left Her Station · She Filters an Entire District's Water. She's Never Moved. · Nobody Believed Her Until She Wrote It Twice · This Animal Has Been in One Spot for 50 Years · The Job That Never Lets You Leave · She Wrote a Warning and Waited · Real Science: This Animal Never Moves and Never Stops Working · The Water Remembers Everything She Sees · She Did Everything Right. It Almost Wasn't Enough. · Meet the Animal Who Can't Escape Bad News · One Post. Fifty Years. Every Drop of Water. · She Can't Come to You. You Have to Come to Her. · The Quietest Triumph in Animopolis · This Cartoon Made Water Filtration Devastating · She Noticed First. Nobody Else Did. · The Inspector Who Waited for Someone to Read Her Note · What a Mussel Taught This City About Paying Attention · Season 2 Episode 3: She Never Needed to Move

**THUMBNAILS (10)** — ★ TOP PICK: Concept 3 — "SOMETHING'S WRONG WITH THE WATER"
WHY: Clean curiosity gap, visually striking close-up, sets up the episode's entire stakes without requiring character context — works cold on the algorithm.

1. Fen at her station, water flowing through | "SHE'S NEVER LEFT THIS SPOT" | calm intrigue
2. Visitor confused at empty counter | "WRONG COUNTER. EVERY TIME." | comedic
3. **Close on the sediment in the water | "SOMETHING'S WRONG WITH THE WATER" ★** | quiet dread
4. Log entry disappearing into a stack | "FILED. NOBODY LOOKED TWICE." | tension
5. The folded, unaddressed note | "SHE DIDN'T KNOW WHO TO SEND IT TO" | intrigue
6. Priya picking up the note wordlessly | "SOMEONE FINALLY NOTICED" | warmth
7. Torn calendar, days piling up | "HOW LONG HAS SHE BEEN WAITING?" | tension
8. Fen reading the reply | "IT WORKED." | quiet triumph
9. Fen back at her post, unchanged | "SHE NEVER NEEDED TO MOVE" | resolution
10. The sediment sample, post-credit | "IT'S STILL THERE" | mystery/anticipation

**SEO DESCRIPTION:**
Fen the freshwater mussel filters every drop of water passing through her district — continuously, without ever once leaving her fixed post. It's not a limitation, it's the job: filtration is literally how she eats. When she detects an unfamiliar sediment in the water, she does everything exactly by the book — and still can't make anyone read it, because she's physically unable to leave her station to make her case in person. A quiet, tense, ultimately triumphant episode about doing your job perfectly and still needing someone else to notice. Real freshwater mussel science throughout: continuous filter-feeding biology, decades-long sessile lifespans, and why mussels are used worldwide as real water-quality bioindicators. Same universe as Animopolis General Hospital and Animopolis Central Junction. Watch Season 2 in order for the full connective threads, or jump in cold — this one stands on its own.

**KEYWORDS:** freshwater mussel cartoon, animal professions season 2, water quality inspector cartoon, animated series real science, bioindicator species animation, animopolis water station, workplace comedy cartoon, kids animation real biology

**TAGS:** animal professions, season 2, freshwater mussel, animated short film, kids animation, workplace comedy, real animal facts, water quality, animopolis, wildlife education, family animation, animal cartoon 2026, science based cartoon, emotional cartoon, character driven animation, short film series, animated universe, kids and family, bioindicator species, environmental science kids

**CHAPTERS:**
0:00 Cold Open: She's Never Moved · 0:30 Wrong Counter · 1:00 The Water Station · 1:35 Something's Not Right · 2:10 Filed as Routine · 2:45 "Everyone Comes Through the Water" · 3:15 The Second Note · 3:50 Priya Notices · 5:00 The Waiting · 5:45 It Worked · 6:15 Back to Work · 7:00 Post-Credit

**ENGAGEMENT:**
- Pinned comment: "Real fact: freshwater mussels are one of the most endangered animal groups precisely because they can't move away from bad water. What do you think Fen's sample turns out to be? 🐚"
- Community post: "New episode. Meet Fen — she's never once left her post, and today that's exactly the problem. Quietest episode of the season so far. Bring patience."
- End screen: Subscribe (largest) → S02E04 thumbnail → S02E02 thumbnail
- Comment questions: (1) Did you notice the sample tray is still there in the post-credit scene? (2) Real freshwater mussels can live 50+ years in one spot — did you know that? (3) What do you think "escalating for full assessment" actually means for Fen next?

**SHORT-FORM CONTENT**
- 5 YouTube Shorts: continuous filtration loop (20s) · the wrong-counter gag (20s) · the folded note beat (15s) · "this animal filters water just by eating" fact (20s) · "it worked" closing beat (20s)
- 3 TikTok scripts: "This animal has never moved from one spot in 50 years" (25s) · "POV: you did everything right and still had to wait" (25s) · "Real science: why this animal can't escape bad water" (25s)
- 3 Instagram Reels: Water Station establishing shot (ambient water audio) · the calendar-tear time-passage sequence (minimal score) · the closing "she never needed to move" beat (quiet piano)

**NARRATION SCRIPT** (for `/youtube-script-images` — 31 timestamps, ~3:44 runtime, 805 words)

*Revised 2026-07-16 — the entire closing third (3:04 through 4:32) stated the episode's theme directly ("That's the whole shape of this episode — not a rescue, not a crisis"), addressed the audience ("Neither do we"), and closed with season-teaser/sign-off commentary ("Season 2 keeps building its quiet threads," "Season 2, Episode 3, complete"). Cut entirely and replaced with a short, grounded close using only what the scene itself set up. Expanded elsewhere with sensory/staging/dialogue detail to hold the 800-850 word target. See `feedback_narration_voice_restraint` memory before editing this script again.*

```
0:00 Dawn at the Water Station — cool blue-green light, glass and steel, a treatment platform built directly over open water, the hum of pumps steady beneath everything. Fen is already working. She has been for longer than the pipework above her.
0:08 Water draws in through one siphon, passes through her, exits clean through the other. Continuous. To her, this isn't a task — it's simply how she eats, how she exists.
0:16 A visitor arrives and walks straight to an empty counter set apart from her actual station. "Hello? Inspector?" "Here," Fen answers, from further back. "I don't come to the counter. Bring it to me."
0:24 The visitor corrects course, a little embarrassed, glancing between the empty counter and the platform, a permit application still in hand. "Nobody does," Fen says, not unkindly. "The first time."
0:32 A wide shot reveals the full platform — pipes, gauges, catwalks, and, small and easy to miss, a single potted plant on the corner of her desk. Every drop that passes through this district passes through her first.
0:40 Close on the filtration, water moving steadily through her — until something changes. A shift in texture, in color, fine grit catching the light where there should be none at all. Subtle. Wrong.
0:48 "That's not right," she says quietly, to herself. She logs it exactly by the book, pen unhurried: "Unfamiliar sediment. Elevated turbidity. Status: monitoring."
0:56 The entry slides into a stack of identical-looking prior reports, dozens deep, ink fading on the oldest ones. Nobody reacts. This is correct procedure. It's also, somehow, exactly how something can matter and still go unnoticed.
1:04 Midday, a small queue forms at the platform's edge — three visitors waiting their turn, none of them at the counter this time, one absently reading the same permit sign twice. Word travels slowly here, but it travels.
1:12 Later, in a quieter hour, a different visitor passes through and makes small talk while waiting on a form. "Must get lonely out here," they say.
1:20 "I see everyone eventually," Fen answers, without looking up, practiced and even. "Everyone comes through the water." The line costs her more than she lets on.
1:28 A third visitor, later still, forgets the rule too and drifts toward the empty counter before catching themselves. "Sorry — right. Bring it to you."
1:36 In a lull between visitors, Fen eats lunch standing at her station, plain and quick, eyes still on the gauges the whole time. The potted plant on the desk corner gets a splash of water from the same hand, without her looking down.
1:44 That evening, alone, she writes a second note — not procedure this time. Something of her own. Folds it carefully. Sets it apart from the stack. No address yet.
1:52 Priya lands at the station, mid-route, businesslike, already checking her satchel. "Delivery for Water Quality. Weekly samples pickup." "Bottom shelf," Fen says. "Marked."
2:00 Priya gathers the sample vials one by one — and notices the folded, unaddressed note sitting apart from everything else on the desk.
2:08 She picks that up too, without asking. "This one too?" A beat. Fen hadn't fully decided to send it. This decides it for her.
2:16 "...Yes," Fen says quietly. "Please."
2:24 Days pass, compressed into one long held breath — a small wall calendar at the edge of frame torn once per beat, counting.
2:32 A new visitor, who hasn't heard the rule yet either, calls out to the empty counter, papers already balanced on it. "Inspector?" "Here," Fen answers, worn smooth by repetition now. "I don't come to the counter."
2:40 "...does anyone tell people that in advance?" the visitor mutters. "No," Fen says, flat, almost amused. The calendar tears another page. Time keeps moving. She keeps working.
2:48 Then, one morning: a reply arrives, set before her, official stamp still fresh, the ink barely dry. She reads it, steady. "Escalating for full assessment. Thank you for the detail."
2:56 She sets it down carefully, beside the calendar. No fanfare. Just the quiet fact of having been heard, finally, because she did everything exactly right.
3:04 She returns to her work — filtering, steady, exactly as she was at dawn. The station hasn't changed at all. Something else has.
3:12 A close insert, later: the original sediment sample, still sitting in its tray, undisturbed, a small label curling at one corner, dust settling faintly on the glass beside it.
3:20 The camera holds a moment longer than the scene requires. Nothing happens. Nobody is here. It isn't finished yet.
3:28 [Black screen]
3:36 Somewhere else in the city, that same sediment keeps moving through water she'll never see, drifting past docks and drainage grates and quiet pipes just like her own, toward a district she's never visited.
[Fade out]
```

---

## PART 3 — CONTINUITY MANAGER SIGN-OFF

**Canon audit: S02-E03**
All canon entries verified in Franchise Tracker:
✓ Fen (Freshwater Mussel) — new character, full profile logged
✓ The Water Station — new location, established
✓ Priya's rebuilt route (from S02E02) shown in active weekly use — advances the season's connective-tissue design
✓ Ripple #3 — unfamiliar sediment logged as "monitoring," undialogued, logged to the Ripple Map (Season 2), pays off S02-E10
✓ No repeated science — continuous filter-feeding, sessile longevity, and bioindicator sensitivity all confirmed new to the Scientific Concepts Log
✓ Season pattern continued: the "direct question / unasked kindness" structural beat (Priya noticing the note without being asked) extends the pattern established in E01–E02

**New animation assets logged:** CHAR-FEN, WATER-STATION-BG (4 variants), CHAR-VISITOR-GENERIC, PROP-MONITORING-LOG, PROP-CALENDAR, PROP-SAMPLE-TRAY (hero prop — must persist to APU-S02-E010). CHAR-PRIYA reused at zero build cost.

**Publishing status:** S02-E03 — APPROVED FOR RELEASE

---
*Publishing Package created: 2026-07-10 | Animal Professions Studio*
