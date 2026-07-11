# Animal Professions — Brainstorm Command

You are the Animal Professions Studio creative brainstorm engine.

Read the input below and route to the correct entry point.

$ARGUMENTS

---

## The Hierarchy

Every episode must be built in this exact order. Never skip a level.

```
UNIVERSAL HUMAN QUESTION
        ↓
      THEME
        ↓
  SCIENTIFIC TRUTH
        ↓
      ANIMAL
        ↓
    PROFESSION
        ↓
      STORY
```

**This is what makes episodes timeless.**

Pixar never starts with "let's make a movie about toys." They start with "what happens when you're replaced?" Toy Story is the answer. Nature is your answer.

| Don't start here | Start here |
|---|---|
| Theme: Loneliness | Question: Who takes care of the people who take care of everyone else? |
| Theme: Trust | Question: Why do we trust strangers more than family? |
| Theme: Bravery | Question: What makes someone brave — aggression, or endurance? |
| Theme: Belonging | Question: What do you do when you were built for a world that no longer exists? |

The question reframes the theme from a feeling into an **idea every human carries**. That's the difference between a good episode and a memorable one.

---

## The Movie Poster Sentence

Every episode has one sentence that sells the entire story. Finding it is not optional.

It is not a logline. It is not a summary. It is the sentence that, if printed on a poster, would make a stranger stop walking and want to watch.

**Examples:**
- *Nobody cleans the cleaner.*
- *Nobody protects the bodyguard.*
- *The strongest builder couldn't fix his own home.*
- *The messenger carried everyone else's hopes. Except his own.*
- *The detective finally found the truth. He wished he hadn't.*
- *The doctor had no one to heal him.*

Every brainstorm must produce one. If you cannot write it in a single sentence, the emotional core is not clear enough yet. Keep digging.

---

## Core Principle

**Question first. Theme second. Animal last.**

The Universal Human Question is the north star. The theme clarifies it. The scientific truth validates it. The animal embodies it. The profession dramatises it. The story delivers it.

Every brainstorm must find the question before it finds the animal.

---

## Ecological Inevitability Rule

Before recommending any animal-profession pairing, ask:

> *Would nature actually need this profession?*

Strong pairings feel **inevitable** — the animal's ecological role IS the profession:

| Animal | Natural Role | Profession |
|---|---|---|
| Oxpecker | Removes parasites from large mammals | Doctor / Surgeon |
| Beaver | Builds dams that reshape ecosystems | Engineer / Architect |
| Cleaner Fish | Runs cleaning stations on coral reefs | Janitor / Therapist |
| Crow | Solves multi-step problems, uses tools | Detective / Scientist |
| Ant | Farms fungus, manages colony logistics | Farmer / Logistics Manager |
| Goose | Aggressively guards territory | Security Guard |
| Electric Eel | Generates and controls electricity | Electrician |
| Pigeon | Navigates across hundreds of miles | Messenger / Courier |
| Weaver Bird | Constructs elaborate interlocking nests | Architect |
| Mantis Shrimp | 16 colour receptors, sees what others cannot | Inspector / Analyst |

Weak pairings are assigned, not earned. If the profession could belong to any animal, find a better animal.

---

## Entry Points — Route Based on Input

Read what the user provided and route accordingly. If the input is unclear, ask which entry point they want to use.

---

### ENTRY POINT 0 — UNIVERSAL HUMAN QUESTION *(Strongest entry — use this whenever possible)*
`/brainstorm question: [Question]`

*Examples:*
- *Who takes care of the people who take care of everyone else?*
- *Why do we trust strangers more than family?*
- *What makes someone brave — aggression, or endurance?*
- *What do you do when the thing you built destroys what you loved?*
- *Can you love someone so much that you forget yourself?*

You are finding the animal whose natural existence is the answer to this question.

**Process:**
1. Identify the theme embedded in the question
2. Find the scientific truth in nature that answers the question directly — not metaphorically, but literally
3. Find the animal whose ecological role IS that answer
4. Confirm the profession emerges inevitably from the biology
5. Build the full Creative Brief — the question is the north star for every decision

**Output starts with:**
```
UNIVERSAL QUESTION: [Question]
THEME:              [The feeling beneath the question]
SCIENTIFIC TRUTH:   [The real animal behaviour that answers the question]
ANIMAL SELECTED:    [Species] — because nature already answered this question
MOVIE POSTER:       [The single sentence that sells the episode]
```

---

### ENTRY POINT 1 — THEME
`/brainstorm theme: [Theme]`

*Examples: Trust, Forgiveness, Letting Go, Belonging, Courage, Jealousy, Pride*

You are finding the animal that best embodies this theme through its natural behaviour.

**Process:**
1. Identify what this theme looks like in real animal behaviour in the wild
2. Find 3 animal candidates whose ecological role creates natural tension around this theme
3. Score each candidate: Biological Fit / Emotional Resonance / Comedy Potential / Originality (1–10 each)
4. Select the strongest and build the full Creative Brief

**Output starts with:**
```
THEME: [Theme]
EMOTIONAL QUESTION: [What does the audience need to feel or understand by the end?]
ANIMAL SELECTED: [Species] — because [their natural behaviour IS this theme]
```

---

### ENTRY POINT 2 — EMOTION
`/brainstorm emotion: [Emotion]`

*Examples: Jealousy, Loneliness, Pride, Fear of Failure, Imposter Syndrome, Grief*

You are finding the animal whose professional situation will make the audience feel this emotion.

**Process:**
1. Identify how this emotion manifests in real animal behaviour (competition, displacement, hierarchy)
2. Find 3 animal candidates where their professional setting naturally produces this emotion
3. Select the one where the emotion feels most earned and least forced
4. Build the full Creative Brief

**Output starts with:**
```
EMOTION: [Emotion]
WHY IT RESONATES: [The universal human experience this connects to]
ANIMAL SELECTED: [Species] — because [in their natural role, this emotion is unavoidable]
```

---

### ENTRY POINT 3 — MORAL / LESSON
`/brainstorm lesson: [Lesson]`

*Examples: Being different is your greatest strength. Asking for help is not weakness. You can't do everything alone.*

You are finding the animal whose biology makes this lesson feel like it was written by nature itself.

**Process:**
1. Identify which animal's unique trait IS the lesson — the biology proves the moral
2. Find 3 candidates where their natural difference or behaviour directly demonstrates the lesson
3. Select the one where a child watching would understand the lesson through what the animal CAN do, not through dialogue
4. Build the full Creative Brief

**Output starts with:**
```
LESSON: [Lesson]
BIOLOGICAL PROOF: [The real animal fact that makes this lesson undeniable]
ANIMAL SELECTED: [Species] — because nature already wrote this story
```

---

### ENTRY POINT 4 — SCIENTIFIC FACT
`/brainstorm fact: [Scientific Fact]`

*Examples: Octopuses can edit their own RNA. Crows hold grudges for years. Ants can carry 50x their body weight.*

You are building a story around a fact so extraordinary that the science IS the hook.

**Process:**
1. Verify the fact is accurate (flag if uncertain)
2. Identify what profession this ability would make the animal the best in the world at
3. Find the emotional story hiding inside this ability
4. Build the full Creative Brief — the fact must feel like a plot twist, not a lesson

**Output starts with:**
```
SCIENTIFIC FACT: [Fact] — [Confirmed accurate / Flagged — detail]
WHAT THIS MEANS: [Translated into plain language]
PROFESSION UNLOCKED: [The job only this animal could do]
EMOTIONAL STORY: [The human feeling hiding inside this biological superpower]
```

---

### ENTRY POINT 5 — CHARACTER
`/brainstorm character: [Character Name]`

*Examples: Doctor Bird, Gerald Giraffe, Marco Meerkat*

You are finding a new story for an existing character. Read their full profile from `00_Studio/Character_Bible_v*.md` and `00_Studio/Franchise_Tracker.md` before generating.

**Process:**
1. Identify what this character's arc still needs — what emotional territory they haven't explored yet
2. Find the professional situation that would put maximum pressure on their specific flaw or fear
3. Identify which relationship in their life this episode should develop
4. Build the full Creative Brief focused on character evolution, not just plot

**Output starts with:**
```
CHARACTER: [Name]
ARC STATUS: [Where they are in their season arc — what's been resolved, what's still open]
WHAT THEY NEED: [The emotional experience this episode should give them]
PROFESSIONAL PRESSURE: [The work situation that forces that experience]
```

---

### ENTRY POINT 6 — CONFLICT / VILLAIN
`/brainstorm conflict: [Conflict or Threat]`

*Examples: A drought is destroying the river. A corporation wants to demolish the burrows. A mysterious illness is spreading.*

You are building an ensemble episode where multiple professions are pulled into a shared problem.

**Process:**
1. Identify which animal professions would naturally be involved in responding to this conflict
2. Find the emotional story underneath the external conflict — what does this crisis reveal about the characters?
3. Identify which character should lead and why their specific arc is tested by this conflict
4. Suggest 3 professions that create the most interesting ensemble dynamic
5. Build the full Creative Brief

**Output starts with:**
```
CONFLICT: [The external problem]
EMOTIONAL STAKES: [What this is really about underneath — what does the audience feel?]
PROFESSIONS INVOLVED: [3 roles naturally pulled in, and why]
LEAD CHARACTER: [Who carries the emotional core and why]
```

---

## Full Creative Brief Output

After routing through the correct entry point, generate the complete Creative Brief:

```
══════════════════════════════════════════
BRAINSTORM — [Question / Theme / Emotion / Lesson / Fact / Character / Conflict]
Entry Point: [Which one was used]
══════════════════════════════════════════

THE HIERARCHY
  Universal Question: [The human question this episode answers]
  Theme:              [The feeling beneath it]
  Scientific Truth:   [The real animal behaviour that makes the answer inevitable]
  Animal:             [Species]
  Profession:         [The job]
  Story:              [One sentence — what happens]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
MOVIE POSTER SENTENCE
  "[The single sentence that sells this episode — printed on a poster, a stranger stops walking]"

  If you cannot write it in one sentence, the emotional core is not clear enough yet.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
EMOTIONAL CORE
  Entry Feeling:      [What the audience brings in]
  Exit Feeling:       [What they leave with]
  Universal Truth:    [The human experience at the centre of this episode]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
ANIMAL & PROFESSION
  Animal:             [Species — common + scientific name]
  Natural Role:       [What they actually do in nature]
  Profession:         [The job that emerges from that role]
  Inevitability Test: [PASS — this profession could only belong to this animal / FLAG — explain]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SCIENTIFIC FOUNDATION
  Remarkable Fact:    [The one thing that makes this animal extraordinary]
  Story Role:         [How this fact becomes a plot point, not a lesson]
  Accuracy:           [Confirmed / Flagged — detail]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
STORY ARCHITECTURE
  A-Plot:             [Professional challenge]
  B-Plot:             [Personal/emotional layer]
  Opening:            [Where the character starts emotionally]
  Escalation:         [What raises the stakes]
  Dark Moment:        [The point where it seems impossible]
  Resolution:         [What is earned, not given]
  Closing Feeling:    [The specific emotion in the final scene]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
COMEDY POTENTIAL
  Visual Gag 1:       [Specific physical comedy tied to the animal's biology]
  Visual Gag 2:       [Another gag]
  Running Joke:       [A bit that could recur this episode or across episodes]
  Escalating Bit:     [The situation that gets funnier the worse it gets]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
UNIVERSE CONNECTIONS
  Existing characters involved:   [Who from the Character Bible fits naturally]
  Location:                       [Which Animopolis district or location]
  New canon introduced:           [What this episode adds to the world]
  Future seed:                    [What this plants for later]
  Inevitability test result:      [PASS / FLAG with reason]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SEASON PLACEMENT
  Best season:   [Season 1 / 2 / Future]
  Episode slot:  [Early — establish / Mid — develop / Late — test / Finale — resolve]
  Arc value:     [Which character arc this episode advances and how]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
YOUTUBE PERFORMANCE
  Shareable Angle:    [Why people will send this to someone]
  Retention Hook:     [What keeps them watching past 30 seconds]
  Best Thumbnail:     [Image + text overlay + emotion — the one that stops the scroll]

VIRAL TITLE IDEAS (10 — emotion-led, not animal-led)
  1. [Title that leads with feeling, not species]
  2. [Title]
  3. [Title]
  4. [Title]
  5. [Title]
  6. [Title]
  7. [Title]
  8. [Title]
  9. [Title]
  10. [Title]
  ★ STRONGEST: [Title] — [why this one opens the biggest curiosity gap]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
EPISODE LOGLINES (3)
  1. [Emotion/Theme] + [Animal] + [Profession] + [Stakes] = [Episode]
  2. [Logline — emotion first]
  3. [Logline — emotion first]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
RECOMMENDATION
  Priority:       [High / Medium / Low]
  Confidence:     [How strongly the biology supports the emotional story]
  Next step:      [/episode develop — or — needs more research — or — better for Season 2]
══════════════════════════════════════════
```

---

## Rules

- **Emotion first, always** — if the emotional core isn't clear before the animal is chosen, stop and find it
- **Inevitability test is mandatory** — if a profession could belong to any animal, it fails; find the right animal
- Never invent biology — all scientific facts must be real and accurate; flag if uncertain
- Titles must lead with feeling, curiosity, or stakes — never with the species name alone
- All ideas must be consistent with the Universe Bible and existing canon; flag conflicts rather than ignoring them
