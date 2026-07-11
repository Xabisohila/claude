# Episode 04 — Publishing Package
## Nobody Cleans the Cleaner
**Code:** APU-S01-E004 | **Status:** Production Ready
**For:** Solo Animator Edition — asset reuse, simple animation, efficient production

---

## STAGE 1 — ANIMATION PRODUCTION GUIDE

### MASTER ASSET REGISTER — Build Before You Animate

Build all backgrounds before touching a single character. The three-shot tea sequence is your most important efficiency: same render used three times.

**BACKGROUNDS — Build in this order**

| ID | Description | Scenes Used | Build Notes |
|---|---|---|---|
| REEF-BG-03 | Break room — small table, two chairs, counter, oil bottle, mug, covered plate | 02, 07, 11 | Build first. Used three times, identical camera. Most valuable single asset. |
| REEF-BG-01 | Waiting room — chairs, reception desk, frosted glass doors, water view behind | 03, 05, 08, 13, 14, 15, 17 | Three lighting variants: morning warm, afternoon cooler, evening low. Same geometry. |
| REEF-BG-02 | Treatment Room 1 — treatment table, oil bottle, frosted glass door, wall speaker | 04, 06, 10, 12, 16 | One lighting state (warm, unchanged). This room does not change. |
| REEF-BG-04 | Reception area / corridor — desk, vase, Wall of Thank-You Cards visible down hall | 15, 17 | Wall of Cards is a background texture — hundreds of small rectangles. No detail needed. |
| REEF-EXT | The Reef exterior — glass frontage, sign, pavement, water hint behind | 01 | Three time variants: pre-dawn (dark), dawn (grey-pink), evening. Same building geometry. |

**CHARACTER RIGS — Build in this order**

| ID | Description | Key Design Notes |
|---|---|---|
| CHAR-CORAL | Cleaner Wrasse, small, blue-green | Hands must animate independently. Expression range: warm/professional, focused/working, private/alone, still. Her HANDS are the performance. |
| CHAR-MAXWELL | Manta Ray, very wide flat shape, dark grey | Mostly static. One visible eye. Large horizontal diamond silhouette. Flat-fill body. No complex rig — he barely moves. |
| CHAR-GERALD | Giraffe, very tall, warm tan | Neck extends above door frames. Door-duck: bend neck, lower head, straighten after. Three-keyframe sequence. |
| CHAR-PENNY | Penguin, compact, black and white | Arms naturally close to sides. Clipboard semi-permanent. One involuntary shoulder-drop expression is essential. |
| CHAR-MARCO | Meerkat, medium-small, warm brown | Alert upright posture. Clipboard semi-permanent. Clipboard is a separate layer — must be animatable independently (it falls). |
| CHAR-PIP | Juvenile sardine, tiny, silver-grey | Simplest rig in the episode. He barely moves. His emotion is in stillness, posture, and position. You don't need facial animation. |
| CHAR-CROW | Crow, compact, all black | Precise, deliberate movement. Opens notebook. Counts chairs. Two expressions: neutral, reading. |
| CHAR-SHRIMP-SMALL | Tiny cleaner shrimp, cream/translucent | Three-part rig: body (oval), two arms (lines), head (small circle). Three keyframes: idle → approach tilt → cleaning action. Professional upright posture is his entire character. Build this last. |

**PROPS**

| ID | Description | Notes |
|---|---|---|
| PROP-MUG | Tea mug — three states | State A: Steam rising (animated wisp loop). State B: No steam, warm tone. State C: No steam, cooler tone. Same geometry — state is the only difference. |
| PROP-PLATE-COVERED | Covered plate / dome cover | Static. Never opens. Never touched after placement. |
| PROP-OIL-BOTTLE | Small oil bottle, slightly off-centre | Two states: off-centre (default), corrected (Coral has touched it). |
| PROP-APPOINTMENT-BOOK | Appointment register | Two states: normal thickness, thin/sparse-page variant. |
| PROP-CLIPBOARD | Standard clipboard | Multiple instances. Marco's must be animatable as a separate falling object. |
| PROP-FLOWER-PIP | Small single flower | Appears on chair at 8:45. Moves to vase at 10:10. |
| PROP-NOTEBOOK-CROW | Crow's battered notebook | "Third anomaly" page must be legible as a close-up — this is a rewatch reward. |

---

### SCENE-BY-SCENE PRODUCTION GUIDE

---

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SCENE 01 | 0:00 — COLD OPEN / QUEUE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CHARACTERS:     Coral; queue of 4–6 silhouettes; Sea Turtle
BACKGROUND:     REEF-EXT (pre-dawn → dawn variants)
OBJECTS:        The Reef sign (unlit → lit), front door
DIFFICULTY:     Medium
ASSET REUSE:    REEF-EXT reused at Scenes 15 (evening), 17 (night).
                Build all three lighting variants now.

ANIMATION:
  - Wide exterior. Street empty. Dark. Reef sign unlit.
  - Coral's silhouette moves through the interior — shadow on glass.
  - One animal arrives at the closed door. Waits.
  - A second arrives. A third. Queue forms silently. Sky barely lightening.
    SIMPLIFICATION: 4 silhouettes — one tall, one wide, one small, one medium.
    Shape variety only. No species detail needed.
  - Door opens from inside. Coral in doorway. Queue files in.
  - Sea Turtle enters, holds up a note.
  - Coral closes the door. SMASH CUT: Title card.

CHARACTER MOVEMENT:
  Coral: Opens door, steps aside, closes door.
  Queue: Static until filing in.
  Sea Turtle: Two steps forward, holds note. Holds.

CAMERA:         Wide static for queue. Cut to medium for door exchange. Static.
EXPRESSIONS:    Coral → professional warm (door open); private (door closes)
TRANSITION:     SMASH CUT to title card → CUT to Scene 02
SFX:            Distant water; footsteps settling; door opening; door closing
MUSIC:          Solo piano enters AFTER queue has formed. Three notes. Unhurried.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SCENE 02 | 0:40 — BREAK ROOM (SHOT ONE / MORNING)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CHARACTERS:     Coral
BACKGROUND:     REEF-BG-03 ← BUILD THIS FIRST.
                Used identically at Scenes 07 and 11.
                Same camera. Same framing. Do not deviate.
OBJECTS:        PROP-MUG (State A — steam), PROP-PLATE-COVERED,
                PROP-OIL-BOTTLE (off-centre)
DIFFICULTY:     Easy (once background is built)
ASSET REUSE:    This exact frame used three times. Build once.

ANIMATION:
  - Coral enters frame. Straightens second chair.
  - Corrects oil bottle (off-centre → corrected).
  - Fills mug. Sets on table. STATE A: steam wisp animating.
  - Lifts plate cover edge — glances at yesterday's lunch — replaces cover.
    Does not eat.
  - Hands wrap around mug.
  - SFX: knock from front. Hands STOP.
  - She looks at the mug. Looks at the steam.
  - She sets the mug down.
  - She closes the break room door behind her.
  - Camera stays: mug, steam rising, empty chair, empty room. Hold 3 seconds.

CHARACTER MOVEMENT:
  Coral: Chair straighten → oil bottle correct → mug pour → plate lift-set
         → mug pickup → STOP → set down → exit. Clean sequence.

CAMERA:         LOCK THIS FRAME. Static. Do not move in this scene or reprises.
EXPRESSIONS:    Coral → private ("Mm." moment) → professional reset (to the door)
TRANSITION:     CUT → Scene 03
SFX:            Kettle boil; mug placed; knock (soft); break room door closing
MUSIC:          Piano continues from Scene 01 — same three notes.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SCENE 03 | 1:10 — ACT ONE / WAITING ROOM
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CHARACTERS:     Receptionist Fish, clients (4–6 silhouettes),
                Pip (far corner), Sea Turtle, Coral (passing through)
BACKGROUND:     REEF-BG-01 (morning warm lighting variant)
OBJECTS:        Clipboard (Receptionist), intake form stack,
                number ticket counter (showing 14), Pip's ticket (47)
DIFFICULTY:     Medium (first time building this background)
ASSET REUSE:    REEF-BG-01 used in Scenes 05, 08, 13, 14, 15, 17.
                Background silhouettes: reuse simple shapes (tall, wide, small,
                medium). No unique designs needed for background animals.

ANIMATION:
  - Wide shot of waiting room. Multiple shapes seated.
  - Receptionist slides intake form across counter.
  - VISUAL GAG: Crab receives form, opens to page 12 with all arms,
    all arms lower simultaneously. Hold 2 seconds. Receptionist makes a note.
  - Receptionist calls "Dave." Three animals begin to stand. Beat. One sits.
    One remains standing too long.
  - CUT to far corner: PIP. Tiny. Silver. Ticket: 47. Counter: 14.
  - Coral passes through. Sees Pip. "One minute, Pip."
  - Pip nods once. Settles back.

CHARACTER MOVEMENT:
  Coral: Walks through, pauses at Pip, keeps moving.
  Pip: Looks up at Coral. Nods. Returns to waiting. No other movement.
  Three Daves: Stand → one sits → one awkward stand → sit.

CAMERA:         Wide static (establishing). Cut to Pip's corner (medium).
                Cut to Coral + Pip exchange (medium).
EXPRESSIONS:    Coral → professional warm
                Pip → patient (no eagerness, no sadness — just patient)
TRANSITION:     CUT → Scene 04
SFX:            Waiting room ambient (low murmur, water sounds); clipboard;
                Coral's footsteps
MUSIC:          Reef woodwind theme — warm, slightly comic
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SCENE 04 | 2:00 — THE MAXWELL SESSION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CHARACTERS:     Coral, Maxwell Ray
BACKGROUND:     REEF-BG-02 (Treatment Room 1) ← build this now
OBJECTS:        Extended treatment table, PROP-OIL-BOTTLE (corrected),
                wall speaker (then removed)
DIFFICULTY:     Medium
ASSET REUSE:    REEF-BG-02 used in Scenes 06, 10, 12, 16.

ANIMATION:
  - Coral at desk reviewing notes. Sets them aside.
  - Maxwell enters. Large. Takes up horizontal space.
  - His eye finds the speaker on the wall.
  - Coral already reaching for speaker before he finishes looking at it.
  - Maxwell settles onto extended table — spreads sideways.
    SIMPLIFICATION: Two keyframes: upright → spread. His silhouette simply
    EXPANDS outward from the table edges. No deformation rig needed.
    His horizontal reach IS the gag.
  - CLOSE-UP INSERT: Table edge. Wellness-branded sticker, corner peeling,
    "MAXIMUM LOAD" text beneath. Hold 2 seconds. Cut back.
  - Coral's hands working at Maxwell's left shoulder.
  - Through frosted glass (background): Pip's silhouette — tiny, still.
  - Maxwell dialogue. Coral dialogue. Working session.

CHARACTER MOVEMENT:
  Maxwell: Enter → settle → spread → hold (static after spreading)
  Coral: Fluid working motion. Precise, unhurried.

CAMERA:         Medium static for dialogue. Close-up insert for table sticker.
                Return to medium.
EXPRESSIONS:    Maxwell → closed/peaceful (eyes closed, at rest)
                Coral → professional focused
TRANSITION:     CUT → Scene 05
SFX:            Door opening; table settling (slight creak); spa ambient silence
MUSIC:          Reef theme — strings and woodwind softening to near-silence.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SCENE 05 | 3:00 — MARCO AND PENNY ARRIVE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CHARACTERS:     Marco, Penny, Pip, Receptionist, background clients
BACKGROUND:     REEF-BG-01 (morning, reuse from Scene 03)
OBJECTS:        PROP-CLIPBOARD (Marco × 2 stacked), intake form (47 pages),
                Pip's ticket (counter now 29)
DIFFICULTY:     Easy (background reuse)
ASSET REUSE:    REEF-BG-01 second use. CHAR-MARCO and CHAR-PENNY from
                prior episode rigs (EP02, EP01).

ANIMATION:
  - Marco arrives. Clipboard first. Already assessing.
  - Receives intake form. Clips to clipboard. PRODUCES SECOND CLIPBOARD.
    Clips first clipboard to second. He now has a clipboard-clipboard.
    Fills in wellness form with measurable efficiency.
    Two nearby clients shift slightly away.
  - Penny arrives, clipboard under arm. Sits. Opens medical textbook.
    Closes. Opens. Closes.
  - Penny spots Marco. Small nod of relief.
  - Coral passes through. "One minute, Pip." Counter: 29.
  - Pip nods. Settles back.

CHARACTER MOVEMENT:
  Marco: Entry → clipboard raise → form receipt → double-clipboard assembly
         → sit and fill form with intent.
  Penny: Sits → textbook out/in/out/in → recognition of Marco → nod.
  Pip: One nod to Coral. No other movement.

CAMERA:         Medium static for waiting room. Two cuts: Marco gag close-up,
                Pip reaction shot.
EXPRESSIONS:    Marco → professional satisfaction (efficient wellness)
                Penny → mild anxiety → relief
                Pip → patient (still, watching, waiting)
TRANSITION:     CUT → Scene 06
SFX:            Clipboard-on-clipboard; waiting room ambient; chair shifting
MUSIC:          Woodwind motif slightly quicker — comedy register
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SCENE 06 | 3:50 — PENNY'S SESSION / FIRST TREMOR
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CHARACTERS:     Coral, Penny
BACKGROUND:     REEF-BG-02 (Treatment Room 1 — reuse from Scene 04)
OBJECTS:        Treatment table, PROP-CLIPBOARD (Penny's — placed on far
                counter by Coral)
DIFFICULTY:     Easy (full background reuse)
ASSET REUSE:    REEF-BG-02 third use.

ANIMATION:
  - Penny on table. Rigidly upright. Coral assessing.
  - Penny's shoulder visibly up near her ear.
    (Make the tension visibly wrong — not subtle. Animation-friendly.)
  - Coral finds the spot. Penny's shoulder drops: one smooth downward
    movement — 3 centimetres of genuine release. Her expression changes
    in the same beat.
  - Penny reaches for clipboard. Coral's hand intercepts it without
    breaking rhythm. Sets it on far counter. One fluid gesture.
  - THROUGH FROSTED GLASS (background action, no cut needed):
    Marco's silhouette visible with stopwatch. Using arm as clipboard.
  - THE FIRST TREMOR: Coral's hands, mid-session. ONE keyframe offset,
    held for 2 frames, returned to normal. Subtle — first-time viewers
    almost miss it. Rewatchers will find it.
    She adjusts grip. Continues. Her face does not change.

CHARACTER MOVEMENT:
  Penny: Rigid arrive → shoulder drop → clipboard reach → intercepted.
  Coral: Fluid working → hands-only tremor (1 keyframe) → grip adjustment
         → continues.

CAMERA:         Medium static. One close-up CUT to Coral's hands at the
                tremor beat. Return to medium.
EXPRESSIONS:    Penny → rigid-professional → involuntary relief ("Oh.")
                Coral → professional focused → [tremor] → professional reset
TRANSITION:     CUT → Scene 07
SFX:            Session ambient; clipboard placed on counter;
                Marco's stopwatch click (faint, through glass)
MUSIC:          Woodwind with gentle comedy edge; softens for tremor beat
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SCENE 07 | 4:40 — BREAK ROOM (SHOT TWO / AFTERNOON)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CHARACTERS:     Coral (briefly)
BACKGROUND:     REEF-BG-03 (EXACT reuse — same locked frame as Scene 02)
OBJECTS:        PROP-MUG (State B — no steam, warm), PROP-PLATE-COVERED,
                PROP-OIL-BOTTLE (corrected), PROP-APPOINTMENT-BOOK (thin variant)
DIFFICULTY:     Easy (identical background, second render)
ASSET REUSE:    REEF-BG-03 second of three uses.
                Only difference from Scene 02: mug state B, appointment book added.

ANIMATION:
  - Same frame as Scene 02. Coral enters.
  - Picks up mug. State B — no steam. Holds it. Sets it down. Does not drink.
  - Phone buzzes. She reads it. Sets it face-down.
  - She moves to leave. Pauses.
  - Opens desk drawer. Takes out PROP-APPOINTMENT-BOOK.
  - Opens to this week: one thin page, half-empty.
  - HOLD ON THE BOOK: 4 seconds. Ecological clue. Camera does not move.
    Coral does not react. She looks at it.
  - She closes it. Returns it to the drawer. Leaves.
  - Camera stays: mug, covered plate. State B. Empty room.

CHARACTER MOVEMENT:
  Coral: Mug pick-up-set-down → phone glance → book open → HOLD (4 sec)
         → close → drawer → exit.

CAMERA:         LOCKED FRAME (same as Scene 02). One insert cut for appointment
                book close-up (the 4-second ecological clue beat).
                Return to locked frame for final hold.
EXPRESSIONS:    Coral → private (briefly) → professional reset
TRANSITION:     CUT → Scene 08
SFX:            Phone buzz; drawer opening; appointment book opening/closing;
                drawer closing; break room door
MUSIC:          Solo piano. Same three notes as Scene 02. Slightly slower.
                The weight is in the tempo.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SCENE 08 | 5:20 — THE AFTERNOON / EMPTY CHAIRS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CHARACTERS:     Pip, remaining clients (fewer than before)
BACKGROUND:     REEF-BG-01 (afternoon lighting variant — slightly cooler)
OBJECTS:        Pip's ticket (counter now 38), empty chair section (right wall)
DIFFICULTY:     Easy (background reuse)
ASSET REUSE:    REEF-BG-01 fourth use.
                SIMPLIFICATION: Do not animate characters leaving. CUT to the
                waiting room already partially empty. The absence is the point.

ANIMATION:
  - Wide shot. RIGHT SECTION: six empty chairs. Remaining clients cluster
    on left. Nobody mentions the empty section. Nobody moves.
  - HOLD on empty section: 3 seconds. Static. No dialogue. No music change.
  - Pip still in corner. Counter: 38. He straightens slightly.
  - Coral passes through. "One minute, Pip." Does not stop.
  - Pip watches her go. Settles back. The patience has weight now.

CHARACTER MOVEMENT:
  Coral: Passes through frame — enters right, exits left. Does not stop.
  Pip: Slight straighten-up at "One minute" → settle back.
       His posture tells the whole story.

CAMERA:         Wide static for empty section reveal. Hold. One cut to Pip's corner.
EXPRESSIONS:    Pip → patient (same expression, different weight)
                Coral → professional (she doesn't register Pip's wait)
TRANSITION:     CUT → Scene 09
SFX:            Waiting room ambient — noticeably quieter than Scene 03.
MUSIC:          Woodwind motif, but low strings shift underneath.
                Same melody, different feeling.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SCENE 09 | 5:50 — MARCO'S BREATHING OPTIMISATION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CHARACTERS:     Marco (silhouette through glass), Penny (in waiting room),
                Coral (voice only)
BACKGROUND:     REEF-BG-01 (reuse — frosted glass door to Treatment Room 2
                as overlay rectangle in background)
OBJECTS:        PROP-CLIPBOARD (Marco's — falls as separate object/layer)
DIFFICULTY:     Easy — this scene is HEARD not seen.
                All comedy is in the audio. Only animation: clipboard silhouette
                falls through glass. Penny's reaction. That's it.

ANIMATION:
  - Shot from waiting room. Penny seated. Frosted glass door to Treatment
    Room 2 visible in background.
  - VOICES through door — no cut inside.
  - Through frosted glass: Marco's silhouette. Stopwatch prop visible.
  - Beat. Beat. Marco's clipboard silhouette drops. LANDS.
    Does not get picked up.
  - Penny's hand moves to her mouth.
  - Hold. From behind the door, silence. Then Marco's small "...oh."

CHARACTER MOVEMENT:
  Penny: Seated, watching the door → hand-to-mouth at clipboard drop.
         That is the full performance.
  Marco (silhouette only): Clipboard falls. No other movement for 3 seconds.

CAMERA:         Medium static on Penny in waiting room. Frosted glass in
                background. No cuts — this is one static shot.
EXPRESSIONS:    Penny → watching/mild concern → hand-to-mouth surprise
                → quiet delight (she understands what happened)
TRANSITION:     CUT → Scene 10
SFX:            Coral's voice through door; Marco's voice through door;
                stopwatch click; CLIPBOARD FALLING (the punchline);
                waiting room ambient under
MUSIC:          Woodwind motif, full comedy register — the last laugh before
                the episode turns.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SCENE 10 | 6:35 — THE SHAKE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CHARACTERS:     Coral, Maxwell
BACKGROUND:     REEF-BG-02 (Treatment Room 1 — same warm light)
OBJECTS:        Treatment table, PROP-OIL-BOTTLE
DIFFICULTY:     Medium — the tremor animation is the key beat.
                This is the emotional turn. Do not rush it.
ASSET REUSE:    REEF-BG-02 fifth use.

ANIMATION:
  - Session resumes. Coral working at Maxwell's shoulder.
  - THE TREMOR: BOTH HANDS, visible shake.
    ANIMATION NOTE: 3–4 keyframe oscillation — undeniable but not theatrical.
    Her hands stop. She grips the table edge with one hand.
    This grip is quiet and private, not dramatic.
  - Maxwell's eye opens. He looks at her without turning his head.
  - Dialogue exchange. Coral: professional override. "I'm fine."
  - Maxwell waits. He does not argue. He does not help. He is patient —
    the same way Pip has been patient all day. His stillness is the performance.
  - Coral: "One moment." She steps out.
  - Camera holds on Maxwell. Still on the table. Looking at the ceiling.

CHARACTER MOVEMENT:
  Coral: Working → tremor → table-grip → stillness → "one moment" exit.
  Maxwell: Horizontal spread (from Scene 04, already set) → eye-open → hold.
           He does not sit up. He does not reach for her. He holds.

CAMERA:         Medium static. CLOSE-UP on Coral's hands for the tremor beat.
                Return to medium for dialogue. Hold on Maxwell after Coral exits.
EXPRESSIONS:    Coral → professional → [hands: visible tremor] → controlled
                recovery → private ("one moment")
                Maxwell → peaceful-closed → open/watching → waiting
TRANSITION:     CUT → Scene 11
SFX:            Session ambient; second tremor (silence — no SFX);
                Coral's footsteps leaving
MUSIC:          Score drops to almost nothing. Piano only. Very quiet.
                The music does not dramatise the tremor — it holds still.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SCENE 11 | 7:20 — BREAK ROOM (SHOT THREE / END OF DAY)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CHARACTERS:     Coral
BACKGROUND:     REEF-BG-03 (EXACT reuse — same locked frame, Scenes 02 and 07)
OBJECTS:        PROP-MUG (State C — cold, no steam), PROP-PLATE-COVERED,
                PROP-OIL-BOTTLE (corrected)
DIFFICULTY:     Easy (third render of the same background)
ASSET REUSE:    REEF-BG-03 third and final use.
                The only difference from prior scenes: mug is cold (State C)
                and Coral SITS DOWN. Both prior scenes she stood and left.
                This time, she stays.

ANIMATION:
  - Same frame as Scenes 02 and 07. Coral enters.
  - Picks up the mug. State C — cold. Holds it in both hands.
    Does not drink.
  - Sets it down.
  - Looks at the covered plate.
  - She SITS DOWN in the chair.
  - Places BOTH HANDS on the table, palms down. Flat.
  - Looks at her hands. The hands that shook.
  - She just looks. Nobody comes in. She does not call anyone.
  - Her lips: barely audible "Mm."
  - HOLD. 5 seconds of stillness. Do not rush.
  - She straightens the second chair (it doesn't need it).
  - She stands. She goes back.
  - Camera stays: the mug, cold. The plate, covered. The empty room.

CHARACTER MOVEMENT:
  Coral: Mug-hold → set down → SIT → hands-on-table → HOLD (the key moment)
         → "Mm." → straighten chair → stand → exit.
         The sitting still is the key animation beat. Less movement = more feeling.

CAMERA:         LOCKED FRAME (same as Scenes 02 and 07). No movement.
                Optional: one very subtle push-in during the sitting-still beat.
EXPRESSIONS:    Coral → private → STILL (most vulnerable of the episode) →
                professional reset (before she stands)
TRANSITION:     CUT → Scene 12
SFX:            Mug on table (softer than before); chair scrape (sitting);
                chair scrape (rising); break room door
MUSIC:          Solo piano. Same three notes. SLOWEST. Longest gaps between
                notes yet. The silence between them is the music.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SCENE 12 | 8:05 — SECOND SHAKE / MAXWELL SPEAKS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CHARACTERS:     Coral, Maxwell
BACKGROUND:     REEF-BG-02 (Treatment Room 1 — reuse, same warm light)
OBJECTS:        Treatment table
DIFFICULTY:     Easy (full reuse; minimal animation)
ASSET REUSE:    REEF-BG-02 sixth use. Maxwell already spread from Scene 04.

ANIMATION:
  - Coral re-enters. Positions hands. Begins again.
  - Three seconds of working. Tremor returns — larger. Cannot stop it.
  - Maxwell's eye opens. He looks at the ceiling, not at her.
  - "She needs a minute." — to nobody. Like a verdict.
  - Beat. Coral's hands still. She looks at Maxwell.
  - Maxwell, eyes at ceiling: "The room can wait."
  - Coral, quietly: "I think I need a minute."
  - Maxwell nods. Barely. Smallest possible nod.
  - HOLD: Maxwell on the table. Completely still. He is making space
    with his body. Let this breathe.

CHARACTER MOVEMENT:
  Coral: Enter → work → tremor (larger) → hands-still → dialogue.
  Maxwell: Eye-open → dialogue (jaw only, no head movement) → nod.
           His stillness after the nod is load-bearing.

CAMERA:         Medium static. Close-up on Coral's hands for the second tremor.
                Return to medium for dialogue.
EXPRESSIONS:    Coral → professional attempt → hands betray it → private
                ("I think I need a minute" is the hardest line she says.
                It should read as such.)
                Maxwell → waiting → verdict-calm
TRANSITION:     CUT → Scene 13
SFX:            Session ambient; second tremor (silence); Maxwell's quiet exhale
MUSIC:          None. Complete silence.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SCENE 13 | 8:45 — "NEXT."
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CHARACTERS:     Coral (alone)
BACKGROUND:     REEF-BG-01 (end-of-day — low warm light, slightly dim)
OBJECTS:        Clipboard (Coral's), Pip's empty chair,
                PROP-FLOWER-PIP (on the empty chair seat — visible and clear)
DIFFICULTY:     Easy — THIS IS THE EMOTIONAL PEAK OF THE EPISODE.
                Simplicity of animation IS the correct choice.
                The less Coral moves, the better this scene works.
ASSET REUSE:    REEF-BG-01 fifth use (new lighting variant only).

ANIMATION:
  - Wide shot. End of day. Last client gathers their things. Waves.
    Door closes behind them. The room is empty.
  - Coral stands at the entrance. Clipboard in hand. She looks at her list.
  - She looks at the empty room.
  - She opens her mouth. "NEXT."
    The word comes out before she knows nobody is there.
  - HOLD: the word in the air. The room does not answer.
    3 FULL SECONDS. DO NOT CUT. DO NOT ADD MUSIC.
    The silence IS the scene.
  - Coral stares at the room. The word arrives back to her.
  - Her eyes find PIP'S CHAIR in the far corner.
  - Pip is gone. On the seat: PROP-FLOWER-PIP.
  - Coral walks toward it. Camera does not follow — she walks OUT of the
    wide shot. Cut to close-up on the flower on the chair.
  - Cut back: CORAL'S FACE. Close-up. Something breaks, very quietly.

  EXPRESSION NOTE: NOT crying. NOT dramatic collapse. The face of someone
  who has just understood something they were not ready to understand.
  A slight downward pull at the corners of the mouth. Eyes that don't
  blink for one beat too long. That's all. Restraint is everything here.

CHARACTER MOVEMENT:
  Coral: Stand at entrance → look at clipboard → look at room → "Next." →
         hold still → register emptiness → walk toward Pip's chair (exits frame).
  Last client: A simple shape exiting is enough. Wave + door close.

CAMERA:         Wide static for the empty room reveal. HOLD.
                Cut to close-up of flower on chair (2 seconds).
                Cut to close-up of Coral's face.
EXPRESSIONS:    Coral → professional-default (calling Next) →
                REALISATION (the word arrives back) →
                SOMETHING-BREAKS (quiet, restrained — most important expression
                in the episode)
TRANSITION:     CUT → Scene 14 (Coral turns; Gerald is there)
SFX:            Door closing (last client); Coral's "Next." (only sound);
                nothing else. Designed silence.
MUSIC:          Score drops out completely. Full silence.
                Music does not return until Scene 14.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SCENE 14 | 9:20 — GERALD
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CHARACTERS:     Coral, Gerald
BACKGROUND:     REEF-BG-01 (same end-of-day lighting from Scene 13)
OBJECTS:        One waiting room chair (Gerald in it), PROP-FLOWER-PIP
                (Coral holds it), front door, PROP-APPOINTMENT-BOOK
DIFFICULTY:     Medium — Gerald's chair-sit and door-duck need attention.
ASSET REUSE:    REEF-BG-01 sixth use. CHAR-GERALD from EP01.
                Door-duck animation from EP01 — adapt for The Reef's
                slightly shorter door.

ANIMATION:
  - Coral turns. Gerald is sitting in one of the chairs. Already there.
    He did not announce his arrival.
  - The chair is visibly wrong for him. Knees are somewhere knees should
    not be. He is completely unbothered. He chose this chair. He is staying.
    COMEDY NOTE: Do not play this as slapstick. His discomfort is real and
    physical. But he is entirely still and comfortable with it. That is what
    makes it character.
  - Dialogue exchange. Gerald: minimal movement.
  - "When's the last time someone asked?" — hold on his face. No music.
    The question sits.
  - Coral looks at the flower. At her hands.
  - She crosses to reception desk. Picks up appointment book.
    Opens to next week. Finds a blank slot. WRITES HER OWN NAME.
    CLOSE-UP INSERT: The pen. Her name being written. Hold on the page.
  - Gerald watches from the chair. He does not nod. He holds still.
  - Gerald unfolds himself from the chair. Physical comedy — he's been
    in the wrong-sized chair this whole time. Let this land.
  - He walks to the front door. HE DUCKS THROUGH THE DOORFRAME.
    EP01 callback: neck bends, head lowers, he passes through, straightens.
  - "Let's just... work with what we've got." — from the other side.
  - Through the glass: his long neck visible above the frame, walking away.

CHARACTER MOVEMENT:
  Gerald: Already seated → minimal movement through dialogue → unfold-from-chair
          (comedy) → walk to door → DUCK THROUGH DOOR → straighten (through glass).
  Coral: Turns → registers Gerald → flower/hands beat → cross to desk →
         write her name → close book.

CAMERA:         Medium static for dialogue. Close-up INSERT for appointment
                book/pen. Wide shot for Gerald's exit and door-duck.
                Hold on the glass door after he's gone.
EXPRESSIONS:    Gerald → comfortable-in-discomfort (chair gag); genuine warmth
                (one look at Coral, not held too long); neutral after asking
                (he does not show he knows he asked the right thing)
                Coral → still/registering → private (the appointment book beat)
TRANSITION:     CUT → Scene 15
SFX:            Gerald's voice through closed door; pen on paper; appointment
                book closing; chair legs on floor; door duck/open/close
MUSIC:          A single held string note enters — barely audible — when Coral
                picks up the appointment book. The sound of a decision being possible.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SCENE 15 | 10:10 — PIP'S FLOWER
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CHARACTERS:     Coral (alone)
BACKGROUND:     REEF-BG-01 (waiting room) + REEF-BG-04 (reception/corridor,
                Wall of Thank-You Cards visible)
OBJECTS:        PROP-FLOWER-PIP (Coral's hand → vase)
DIFFICULTY:     Easy
ASSET REUSE:    REEF-BG-01 seventh use. REEF-BG-04 first use.
                Wall of Cards = background texture. Hundreds of small rectangles.
                No individual card needs to be readable.

ANIMATION:
  - Coral in empty waiting room, holding Pip's flower.
  - She looks down the corridor toward the Wall of Cards.
  - REVERSE ANGLE or pan: the Wall. She passes this every day.
    She looks at it as if for the first time.
  - She walks to the reception desk. Places Pip's flower in the vase.
    NOT in the break room. HERE — where people come in first.
  - She looks at the flower in the vase. She doesn't step back to admire
    it. She places it, and the act is enough.

CHARACTER MOVEMENT:
  Coral: Hold still with flower → look at Wall of Cards → walk to desk →
         place flower in vase → hold (briefly) → still.

CAMERA:         Medium static for waiting room. One pan or cut to Wall of Cards.
                Cut to Coral at reception desk placing flower.
EXPRESSIONS:    Coral → private (soft — she's been seen and doesn't know what
                to do with it) → quiet resolution
TRANSITION:     CUT → Scene 16
SFX:            Vase settling; water in vase; evening ambience outside
MUSIC:          The Reef's piano theme — soft. Same notes from Scene 02 (the
                break room morning), played now with space around them.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SCENE 16 | 10:45 — TAG: THE TINY SHRIMP
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CHARACTERS:     Coral, CHAR-SHRIMP-SMALL
BACKGROUND:     REEF-BG-02 (Treatment Room 1 — final reuse)
OBJECTS:        Treatment table (Coral on it — lying, supine)
DIFFICULTY:     Easy — the shrimp is 3 keyframes.
                The emotional weight comes from staging and stillness.
ASSET REUSE:    REEF-BG-02 seventh and final use.
                Coral needs a new pose (lying) — same rig, new keyframe.

ANIMATION:
  - Coral on the treatment table. Lying down. Eyes closed.
    Hands at sides. STILL. This is what the whole episode built toward.
  - A tiny sound. Movement at the base of the table.
  - CHAR-SHRIMP-SMALL emerges. Approaches from foot-end of table.
    Upright. Professional. Tilts head at Coral's left shoulder.
  - THREE KEYFRAMES:
    KF1: Shrimp approaches. Upright. Observing.
    KF2: Shrimp tilts head. Professional assessment. (This is the comedy beat.)
    KF3: Shrimp begins cleaning. Two small arms active. Focused.
  - Coral's eyes open. She looks at the shrimp. The shrimp does not look back.
    It is working.
  - Coral looks at the ceiling.
  - CORAL'S SHOULDER: one subtle keyframe — her left shoulder drops a few
    millimetres. Involuntary. THE SAME MOVEMENT AS PENNY'S SHOULDER IN
    SCENE 06. The audience will recognise this. It is the same release.
    It is intentional.
  - Coral closes her eyes. She lets it continue.
  - HOLD: 5 seconds. Coral on the table. The shrimp working. The room quiet.
  - Slow fade to black.
  - TITLE CARD: Nobody cleans the cleaner. (Hold 4 seconds.)
  - Fade out.

CHARACTER MOVEMENT:
  Coral: Eyes-closed lying → eyes-open → look-at-ceiling →
         shoulder drop (involuntary, subtle) → eyes-close.
         Minimal head and eye movements on a lying rig.
  Shrimp: KF1 approach → KF2 head-tilt → KF3 cleaning-arms. That's it.

CAMERA:         Medium static. One close-up cut to shrimp's face-tilt
                (the comedy beat). Return to medium.
                The wide shot at the end — Coral on the table, tiny shrimp
                working — is the Movie Poster Sentence made into an image.
                Hold it. Don't cut early.
EXPRESSIONS:    Coral → still/closed → open/seeing → at-ceiling →
                shoulder-release → closed/peaceful
                Shrimp → professional-focused (one expression; it is absorbed
                in the work)
TRANSITION:     SLOW FADE TO BLACK → Title card → Fade out → Scene 17
SFX:            Nothing. The room. No score, no SFX. Designed silence.
MUSIC:          The Reef's woodwind theme — full return. All instruments.
                Unhurried. First time we've heard the full theme since the
                opening. It lands because we've been without it.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SCENE 17 | 11:20 — POST-CREDIT: CROW
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CHARACTERS:     Detective Crow
BACKGROUND:     REEF-BG-01 (night variant — desk lamp only, dark outside)
OBJECTS:        Reception desk lamp, PROP-FLOWER-PIP (in vase, still there),
                PROP-NOTEBOOK-CROW, empty chairs (right section)
DIFFICULTY:     Medium — Crow's movement and notebook reveal need care.
ASSET REUSE:    REEF-BG-01 eighth and final use (night variant).
                PROP-FLOWER-PIP: the same flower Pip left, Coral placed,
                Crow now notices. The continuity of the object IS the meaning.

ANIMATION:
  - The waiting room. Only the desk lamp on. Dark outside.
  - A knock. Door opens. DETECTIVE CROW enters. Does not call out.
    Movements deliberate and economical — always how he moves.
  - He walks through the room. Does not sit. LOOKS at the chairs.
  - Moves to the empty section. Touches each empty chair briefly with
    one finger. Counting. He counts six.
  - Crosses to Pip's corner. Empty. Pauses. Looks at the reception desk.
    The flower in the vase. He registers this.
  - Opens PROP-NOTEBOOK-CROW. Writes.
  - CLOSE-UP ON NOTEBOOK PAGE: The handwriting. Must be legible.
    "Fewer reef clients. Third anomaly."
    This is a rewatch reward. The text must be actually readable in frame.
  - He closes the notebook. He looks at the room one more time.
  - He leaves. The door closes.
  - Camera stays: the lamp, the vase, the flower, the empty chairs.
  - SMASH TO BLACK.

CHARACTER MOVEMENT:
  Crow: Enter → walk through room → count chairs (touch each) → cross to
        Pip's corner → pause at desk → open notebook → write → close →
        exit. All movement precise and unhurried. Crow does not rush.

CAMERA:         Medium static for room entry and chair-counting.
                CLOSE-UP for notebook text — must be readable.
                Wide static for the final hold after Crow exits.
EXPRESSIONS:    Crow → neutral-observing throughout;
                one beat of something (not alarm, not satisfaction) when
                he writes — the audience sees he has connected something.
TRANSITION:     SMASH TO BLACK.
SFX:            Door opening; footsteps; chair-touch (six times, quiet);
                notebook opening; pen on paper; notebook closing;
                footsteps; door closing. Then: nothing.
MUSIC:          None. Silence throughout.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

### RECOMMENDED PRODUCTION ORDER

Build in this sequence for maximum efficiency.

```
TIER 1 — FOUNDATION (build before any animation)
  ├── REEF-BG-03 (break room) — the 3-shot tea sequence depends on this
  ├── REEF-BG-01 (waiting room) — used in 8 scenes
  ├── REEF-BG-02 (treatment room 1) — used in 7 scenes
  └── Character rigs: CHAR-CORAL, CHAR-MAXWELL (appear first)

TIER 2 — FIRST ANIMATION PASS (batch by location)
  ├── Scenes 02 + 07 + 11 together (identical frame, prop state changes only)
  ├── Scenes 03 + 05 + 08 + 13 together (waiting room, morning to night)
  └── Scenes 04 + 06 + 10 + 12 + 16 together (Treatment Room 1)

TIER 3 — REMAINING CHARACTERS AND SCENES
  ├── REEF-EXT (3 light variants) → Scene 01
  ├── CHAR-GERALD → Scene 14
  ├── CHAR-CROW + REEF-BG-04 → Scenes 15 + 17
  └── CHAR-SHRIMP-SMALL → Scene 16 (last, simplest, most important)

TIER 4 — SOUND AND MUSIC PASS
  ├── Solo piano track: three notes. Composed once. Used in Scenes 02, 07, 11.
  ├── Woodwind theme: composed once. Used in Scenes 03, 04, 05, 14, 15, 16.
  └── SFX library: compile all sound effects before audio edit.
```

---

## STAGE 2 — YOUTUBE STRATEGIST: PUBLISHING PACKAGE

---

### TITLES (20)

```
1.  She's Helped Everyone in the City. Who Helps Her?
2.  Nobody Cleans the Cleaner
3.  The Wellness Expert Who Never Takes a Day Off
4.  She Knows Exactly What You Need. That's the Problem.
5.  2,000 Clients. Zero Days Off.
6.  She Treats Everyone. Except Herself.
7.  The Appointment She Never Books
8.  She Said "One Minute" to the Same Little Fish Three Times
9.  The Healer Who Forgot She Could Be Healed
10. A Tiny Fish Runs the Most Important Spa in the City
11. What Happens When the Person Who Helps Everyone Needs Help?
12. He Just Sat There and Said One Question. That Was Enough.
13. The Tea That's Been Cold Since Morning
14. The Smallest Client She Never Got To
15. She Wrote Her Own Name in the Appointment Book for the First Time
16. When the Best Helper in Animopolis Finally Stops
17. The Fish Who Keeps Everyone Together Is Falling Apart
18. She Knew Where Everyone's Pain Was. Not Her Own.
19. The Last Client of the Day Left a Flower
20. Something Is Wrong at the Reef (And Nobody's Talking About It)

★ TOP PICK: "She's Helped Everyone in the City. Who Helps Her?"
WHY: Classic setup-reversal curiosity gap. First half establishes competence
     and goodness — audiences like this character before the question lands.
     Second half creates irresistible forward pull. Targets parents and
     caregivers (high share and comment probability). No spoilers. Works
     for first-time viewers. "city" signals scale. Short enough to read
     in a thumbnail caption.
```

---

### THUMBNAILS (10)

```
1.  ★ TOP PICK
    IMAGE:   Coral (tiny) lies on the treatment table, eyes closed, as a
             tiny shrimp works professionally at her shoulder. Warm light.
    TEXT:    "NOBODY CLEANS THE CLEANER"
    EMOTION: Peace after a long, hard day. The smallest possible helper.
    WHY:     The Movie Poster Sentence made into an image. The entire episode
             concept reads in one thumbnail: a carer who finally gets cared for.
             Scale contrast (tiny fish, even tinier shrimp) creates immediate
             visual interest. "Earned peace" performs better in thumbnails
             than "unresolved suffering."

2.  IMAGE:   Split composition. LEFT: long queue of silhouettes in the dark.
             RIGHT: Coral at a table, cold cup of tea, nobody else around.
    TEXT:    "SHE HELPED EVERYONE."
    EMOTION: Isolation within busyness.

3.  IMAGE:   The waiting room, end of day. Coral centre-frame, tiny, alone,
             mouth open — "Next." An empty chair in the corner with a flower.
    TEXT:    "NEXT."
    EMOTION: The word before the silence. Immediately legible.

4.  IMAGE:   Coral's hands — close-up, trembling slightly. Uniform visible.
    TEXT:    "SHE'S BEEN DOING THIS FOR YEARS. TODAY WAS DIFFERENT."
    EMOTION: Vulnerability visible in the hands. Adult audience hook.

5.  IMAGE:   Gerald in a waiting room chair that is completely wrong for him.
             Knees at ear level. Looking genuinely comfortable.
    TEXT:    "HE SAT IN THE WRONG CHAIR. THAT WAS THE WHOLE THING."
    EMOTION: Warmth and comedy.

6.  IMAGE:   Three panels side-by-side: Tea with steam / Tea no steam /
             Tea cold, still there.
    TEXT:    "THREE TIMES. SHE NEVER DRANK IT."
    EMOTION: Accumulation of self-neglect. Immediately relatable.

7.  IMAGE:   PIP — tiny silver fish — alone in a big chair, number ticket 47.
             Counter in background shows a much lower number.
    TEXT:    "HE WAITED ALL DAY."
    EMOTION: Kids layer visible in one image. Children recognise this immediately.

8.  IMAGE:   Coral's face, close-up, at the moment she says "Next." —
             the realisation expression. Not crying. The quiet break.
    TEXT:    "SHE SAID IT BEFORE SHE KNEW NOBODY WAS THERE."
    EMOTION: The most precise emotional moment. High share probability.

9.  IMAGE:   The reception desk. The vase. Pip's flower — the only colour
             in the frame.
    TEXT:    "HE LEFT HER SOMETHING ANYWAY."
    EMOTION: Quiet generosity. Low-key devastating.

10. IMAGE:   Detective Crow at the desk at night. Notebook open. Visible text:
             "Third anomaly."
    TEXT:    "SOMETHING IS WRONG AT THE REEF."
    EMOTION: Mystery. Post-credit hook for engaged viewers.
```

---

### SEO PACKAGE

**DESCRIPTION (150–200 words):**
```
She arrived before the sun came up. They were already waiting.

Coral the Cleaner Wrasse runs The Reef — Animopolis's most essential
wellness practice. She has a six-week waiting list, knows every client by
name, and hasn't taken a day off in longer than she can remember. She's
helped everyone. Today, her hands won't stop shaking.

This is Episode 4 of Animal Professions — an animated series where animals
hold human jobs in the city of Animopolis. Each episode is a standalone short
film built around real animal science.

The Bluestreak Cleaner Wrasse really does run a cleaning station visited by
up to 2,000 clients per day. Experimental removal of the station causes reef
diversity to decline within weeks. The station is not optional. Neither is Coral.

This episode contains: a tiny fish named Pip, a cold cup of tea, one question
from a giraffe in the wrong chair, and the smallest professional in the city
doing the most important job.

Part of the Animal Professions universe. New episodes in Season 1. Watch from
any episode — no prior viewing required.
```

**KEYWORDS:**
```
animated short film, animal professions, animated series, kids animation,
family animation, emotional animated short, Pixar style animation, cleaner wrasse,
burnout animation, self-care animated, workplace comedy animation, animals with jobs,
animated animals cartoon, heartwarming animation, animal science animation, Animopolis
```

**TAGS (15–20):**
```
animated short film, animal professions, animals with jobs, animated series,
family animation, emotional animation, burnout, self-care, cleaner wrasse,
Pixar style, animated animals, kids cartoon, animated comedy, short film,
animal science, wellness, animated short, cartoon animals, Animopolis,
Animal Professions Season 1
```

**CHAPTERS:**
```
0:00  — The Line That Forms Before Dawn
0:40  — One Cup of Tea (She Won't Come Back For It)
1:10  — Welcome to The Reef
2:00  — 2,000 Clients (She Remembers All of Them)
3:00  — Wellness Day (Clipboard Mandatory)
3:50  — One Minute, Pip
4:40  — The Appointment Book Nobody Opens
5:20  — Six Empty Chairs (Nobody Mentions It)
5:50  — How Many Breaths Per Minute Is Optimal
6:35  — The Shake
7:20  — The Third Cup of Cold Tea
8:05  — The Room Can Wait
8:45  — Next.
9:20  — Gerald Sits in the Wrong Chair
10:10 — Pip's Flower
10:45 — Nobody Cleans the Cleaner
11:20 — [STAY FOR THIS] Something Someone Noticed
```

---

### ENGAGEMENT PACKAGE

**PINNED COMMENT:**
```
Who was your Pip today? 🐟
(Someone you kept meaning to get back to but never did.)

Next episode: EP05 is coming. Something is wrong near the waterfront
and we need a builder.
```

**COMMUNITY POST (post upload day):**
```
EP04 is up. Nobody Cleans the Cleaner.

We've been building toward this episode since EP01. Coral was always going
to be in this series. She was always going to be the one who couldn't use her
own expertise on herself. We just had to wait until you knew the world well
enough to feel it.

There's a tiny fish named Pip. There's a cold cup of tea. There's a giraffe
in the wrong chair.

The first person to find the thing in the post-credits gets a free rewatch of
EP01–03 to count how many times it was already there. 🔍
```

**END SCREEN STRATEGY:**
```
1. EP01 "The Long Reach" — centre. New viewers should start here.
   Label: "Start from the beginning → EP01"
2. Animal Professions Season 1 Playlist — for binge-watchers.
   Label: "Watch the full series"
3. Subscribe button — visible.
```

**COMMENT QUESTIONS:**
```
1. "Did you catch what Detective Crow wrote in his notebook? 👀
   (Tip: stay after the credits)"

2. "Which scene hit differently than you expected? The tea? 'Next.'?
   The flower? Gerald just... sitting there?"

3. "Coral said 'one minute' to Pip three times. Has someone ever
   said 'one minute' to you for a very long time?"
```

---

### SHORT-FORM CONTENT

**YOUTUBE SHORTS (5)**

```
Short 1 — "NEXT." (35s)
HOOK:    "She said one word to an empty room. That's the whole episode."
VISUAL:  The "Next." scene — Coral at the entrance, empty room, the word,
         the silence, the flower on the chair.
CTA:     "Full episode above ↑ Nobody Cleans the Cleaner"

Short 2 — The Three Teas (20s)
HOOK:    "One cup of tea. Three times. She never drank it."
VISUAL:  Quick cut: tea steaming / no steam / cold, still there.
         Text overlay on each cut: MORNING / AFTERNOON / STILL THERE.
CTA:     "Watch the full episode — link above ↑"

Short 3 — Marco Breathing Optimisation (20s)
HOOK:    "When the hospital administrator tries wellness."
VISUAL:  The frosted glass silhouette + clipboard fall.
         Audio: "Nobody times their exhales with a stopwatch." / "I'm
         optimising." / [CLIPBOARD FALLS] / "...oh."
CTA:     "More Animal Professions ↑"

Short 4 — The Tiny Shrimp — no context (45s)
HOOK:    "This is the last 40 seconds of the episode. No context."
VISUAL:  Coral on the table, shrimp approaches, she lets it. Title card.
CTA:     "Full episode above. It earns this ending."

Short 5 — The Queue in the Dark (25s)
HOOK:    "She got there before the sun came up. They were already waiting."
VISUAL:  Pre-dawn exterior → queue forming → door opens.
         Text: "She runs the most important spa in the city." /
               "She hasn't taken a day off in years." /
               "Today, her hands started shaking."
CTA:     "Find out what happens ↑"
```

**TIKTOK SCRIPTS (3)**

```
Script 1 — "The Tea" (35s)
HOOK:    "This animated show just destroyed me with a cup of tea."
BODY:    "She makes tea first thing in the morning. Then someone knocks.
          She doesn't drink it. She helps them. Then another. Then another.
          She passes the break room three times — the tea is getting colder
          each time. She never drinks it. By the end of the episode, she
          finally sits down for the first time all day. The tea is cold.
          The plate from yesterday's lunch is still there."
PAYOFF:  "The whole episode is in one cold cup of tea. I did not expect
          to cry about a mug."
CTA:     "Full episode on YouTube. Link in bio. Nobody Cleans the Cleaner."

Script 2 — "One Minute, Pip" (40s)
HOOK:    "There is a tiny fish named Pip. He waited all day. He never got seen."
BODY:    "He sat in the waiting room with his little number ticket. The number
          was 47. The counter started at 12. She kept passing through the room.
          'One minute, Pip.' First time. Second time. Third time.
          By the end of the day, when she finally walked out — the waiting room
          was empty. His chair was empty."
PAYOFF:  "On the seat: a small flower. He left it before he went. He didn't
          leave angry. He just left something anyway. That's the B-plot.
          That's also the whole episode."
CTA:     "Full episode on YouTube. Link in bio."

Script 3 — "Gerald sat in the wrong chair" (45s)
HOOK:    "Best scene in this episode: a character just sits in a chair.
          That's it."
BODY:    "She's been falling apart quietly all day — shaking hands, cold tea,
          the little fish she never got to. She walks out into the empty waiting
          room and says 'Next' to nobody, by reflex, before she realises the
          room has no answer. She turns around. Her friend is sitting in one of
          the chairs. It's way too small for him. He looks deeply uncomfortable.
          He is not moving. He just asks: 'When's the last time someone asked?'"
PAYOFF:  "He doesn't book her appointment. He doesn't fix anything. He just
          makes enough space for her to fix it herself. Then he ducks through
          the doorframe and leaves."
CTA:     "Full episode on YouTube. Link in bio. Nobody Cleans the Cleaner."
```

**INSTAGRAM REELS (3)**

```
Reel 1 — The Tea
VISUAL:  30-second montage: three tea shots → Coral at "Next." →
         flower on the chair → tiny shrimp → title card.
CAPTION: "She made herself tea this morning. Three times she passed it.
          Three times she didn't drink it. This is her day. 🫖
          Nobody Cleans the Cleaner — new episode, link in bio.
          #AnimalProfessions #AnimatedShort #Burnout #Animation"
AUDIO:   The solo piano from the episode.
CTA:     "Full episode — link in bio."

Reel 2 — "Next."
VISUAL:  The "Next." scene in full: 35 seconds. No trimming. Let the silence work.
CAPTION: "She said it before she knew nobody was there.
          'Next.'
          The room had no answer.
          🥹 Animal Professions EP04 — link in bio.
          #Animation #EmotionalAnimation #AnimatedShort #AnimalProfessions"
AUDIO:   No music — the silence IS the audio. Caption dialogue for accessibility.
CTA:     "Watch the full episode — link in bio."

Reel 3 — Marco's Clipboard
VISUAL:  Scene 09 in full: 20 seconds. The frosted glass. The voices.
         The clipboard fall. Penny's reaction.
CAPTION: "Nobody times their exhales with a stopwatch.
          (Marco did.)
          (The clipboard did not survive.)
          😭 Animal Professions EP04 — link in bio.
          #AnimalProfessions #AnimatedComedy #Animation #Funny"
AUDIO:   The comedy woodwind theme; the clipboard SFX as the punchline.
CTA:     "Full episode — link in bio."
```

---

### Narration Script (for `/youtube-script-images`)

```
0:00 The Waterfront district. Before dawn. The street is dark and completely empty.
0:08 A single figure arrives at the far end of the street — small, unhurried, already in work clothes.
0:16 Coral the Cleaner Wrasse lets herself in through The Reef's front door. The lights come on inside.
0:24 She straightens the second chair in the break room. She corrects the oil bottle on the counter — slightly off-centre, now aligned. She pours a mug of tea.
0:32 A covered plate from yesterday is on the table. She doesn't lift the cover. A knock from the corridor. She sets the mug down.
0:40 Outside: animals arriving from every direction, forming a queue in the dark. The door is still closed. She hasn't opened it yet.
0:48 The waiting room: every shape and size — a manta ray across three chairs, a hedgehog with a briefcase on her knees, a crab opening a 47-page intake form with all eight arms simultaneously.
0:56 "Page twelve is your relationship with Tuesdays. Some clients find it confronting."
1:04 In the far corner: Pip. A juvenile sardine, tiny, completely still. Ticket number 47. The counter shows 14. He settles in.
1:12 Coral calls his name from across the room: "One minute, Pip." She disappears into Treatment Room 1.
1:20 Treatment Room 1. Maxwell Ray arrives. He is a Manta Ray, broadly built. He closes the door. His eyes find the speaker on the shelf.
1:28 "Is that—" "Already off." "You remembered." "I remember everything, Maxwell."
1:36 Maxwell spreads across the extended treatment table. A "MAXIMUM LOAD" warning sticker is visible beneath the wellness branding. One corner is peeling.
1:44 Coral's hands find the exact tension point on his left shoulder — the same point, every week, for three years.
1:52 He notices she came in earlier than usual. "How's the left shoulder?" "Same." Both of them know the answer to the real question.
2:00 Marco Meerkat arrives for mandatory Hospital Staff Wellness Day — his own scheduling initiative. He is very pleased about this. He begins assessing the waiting room for operational inefficiencies.
2:08 Penny arrives behind him. She sees Marco. "Oh thank goodness. It's not just me."
2:16 Pip, still in the corner. Counter: 29. Coral passes: "One minute, Pip." He nods. He's heard this before.
2:24 Penny's session. She sits rigidly upright on the treatment table. "You can relax." "I am relaxed. My pulse is within normal parameters."
2:32 Coral's hands find the spot. Penny's shoulder drops three centimetres. Something involuntary releases in her face. "Oh."
2:40 Coral calmly lifts the clipboard from Penny's hands and places it on the far counter. Penny: "That's—" "It'll be there when we're done."
2:48 Through the frosted glass: Marco in the waiting room, timing his breathing with a stopwatch.
2:56 Coral's hands working. Then — barely perceptible — a tremor. One involuntary shake. She adjusts her grip and presses on. Penny didn't notice. We did.
3:04 Break room, second visit. The tea is warm now, not hot. The appointment book: this week's page — thin, half-empty. The reef clients are not coming. She closes it.
3:12 Afternoon. The waiting room. Six chairs along the right wall: empty. Nobody moves to fill them. Nobody says anything.
3:20 Marco's session, heard through the frosted glass. "Nobody times their exhales with a stopwatch." A pause. A clipboard falls to the floor. Another pause. "...oh."
3:28 Treatment Room 1, later. Coral working on Maxwell. Both hands: the tremor returns, larger this time. She grips the edge of the table.
3:36 Maxwell's eye opens. He waits one beat. Then: "She needs a minute." He says it to the room.
3:44 Coral, very quietly: "I think I need a minute." Maxwell, immediately: "The room can wait."
3:52 Break room, third visit. The same shot. The tea is cold. The plate: still covered. The oil bottle: perfectly aligned. The only thing in the room that has not changed since morning.
4:00 Coral sits down. Both hands flat on the table. She looks at them. Nobody comes in. She just sits.
4:08 End of day. The waiting room empty. Coral stands at the entrance, clipboard ready, and says by reflex: "Next."
4:16 Silence. The word hangs in the room. She really looks at the empty chairs.
4:24 The far corner chair: a small flower. Left by Pip, who waited all day and eventually had to go.
4:32 Gerald Giraffe is sitting in a waiting room chair that is entirely the wrong size for him. He doesn't explain. "When's the last time someone asked?"
4:40 Coral at the reception desk. She opens the appointment book to next week. She finds a Wednesday morning. She writes her own name.
4:48 Gerald unfolds himself from the chair. He ducks through The Reef's front doorframe. From outside, his voice: "Let's just... work with what we've got."
4:56 Coral looks at the Wall of Thank-You Cards — hundreds of them, covering the corridor wall floor to ceiling. She's passed it every day.
5:04 She places Pip's flower in the vase at reception. Where the next person through the door will see it first.
5:12 Treatment Room 1. Coral is lying on her own table. Eyes closed. A tiny cleaner shrimp emerges from underneath and begins to work on her shoulder. She lets it.
5:20 Post-credit: Detective Crow lets himself in after close. He moves through the empty waiting room, touching each empty chair with one finger, counting.
5:28 He stops at Pip's chair. He opens his notebook. He writes: "Fewer reef clients. Third anomaly." He closes it. He leaves.
```

---

## STAGE 3 — CONTINUITY MANAGER: FINAL REVIEW

---

### EPISODE REVIEW CHECKLIST

```
Timeline error?             CLEAR — EP04 follows directly from EP03.
                            Sea turtle bridge confirms episode sequence.

Contradictions?             CLEAR — all established canon honoured.
                            Gerald's catchphrase cross-character use is
                            intentional and logged.

Science accuracy?           CLEAR — Grutter 1995 (2,000 clients/day) and
                            Bshary & Würth 2001 (individual memory) used
                            as confirmed at development stage.
                            No new science introduced without logging.

Character consistency?      CLEAR — all characters behave per Character Bible.
                            Maxwell's pan flute note confirmed. Crow post-credit
                            only, consistent with season arc plan.

Relationship consistency?   CLEAR — Gerald/Coral first real conversation
                            confirmed. Maxwell as established three-year client.

Forgotten mysteries?        CLEAR — anonymous note on Gerald's locker (EP01
                            thread) is not due to advance in EP04. The
                            "ANOMALIES" section in Marco's diary (EP02) not
                            advanced — appropriate.

VERDICT: APPROVED — all canon logged, Franchise Tracker updated
```

---

### NEW CANON LOGGED (production script additions)

```
FROM THE PRODUCTION SCRIPT (final canon source):
  - Pip confirmed as juvenile sardine
  - Pip's flower placed in reception vase by Coral (not break room — important)
  - Gerald's door-duck confirmed at The Reef (new location)
  - Penny's clipboard removed by Coral mid-session (new running gag entry)
  - Marco's clipboard falls on floor in Treatment Room 2 (arc crack confirmed)
  - CHAR-SHRIMP-SMALL: professional posture, works on Coral's shoulder
  - Coral's shoulder drop: same involuntary release as Penny's — confirmed
    visual callback (she receives the same thing she gives)
  - Wall of Thank-You Cards: Coral looks at it for the first time
  - Coral writes her own name in the appointment book (Wednesday morning)
```

---

### RUNNING GAGS — UPDATED ENTRIES

```
Oil bottle misalignment (Coral)       → uses: 1    (correction in cold open)
Gerald door-duck                      → uses: 2    (EP01 + The Reef door)
Maxwell/pan flute                     → uses: 1    (file note: "NO PAN FLUTE.")
Intake form 47 pages                  → uses: 1    (Pip's form)
Marco clipboard in wrong setting      → uses: 1    (wellness spa)
Marco clipboard falls                 → uses: 1    (NEW VARIATION — separate from above)
Penny clipboard removed by Coral      → uses: 1    (NEW VARIATION)
Gerald's catchphrase used on Coral    → uses: 1    (first cross-character use)
```

---

### FUTURE SEEDS CONFIRMED

```
- Pip will return. He waited all day and was not seen. He left something
  anyway. This is not resolved.

- Coral's Wednesday appointment with herself: she booked it. Whether she
  keeps it is a future story.

- CHAR-SHRIMP-SMALL: available as recurring bookend for all Coral episodes.
  Appears when Coral finally allows herself to be cared for.

- The Wall of Thank-You Cards: Coral looked at it once. The second time
  will be significant.

- Construction crew at Waterfront: seeds EP05.
```

---

*Pipeline 3 complete. Episode 04 "Nobody Cleans the Cleaner" is cleared for production.*
*Assets registered. Canon logged. Publishing package ready.*
