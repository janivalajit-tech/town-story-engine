# The GUS TOWN idea generator

How to make new, original GUS TOWN story ideas whenever they're asked for. Claude follows these steps, and `gus_story.py seeds` gives random starting sparks.

## Steps (every time)

1. **Read** `STORY_BIBLE.md` (cast, canon, gags) and `story_db.json` (what already exists, and the canon facts).
2. **Spark:** `python gus_story_intelligence/gus_story.py seeds 10` prints random category × place × cast × kid-moment combinations. Use them as prompts, not answers.
3. **Brainstorm wide, throw away the first third.** The first ideas are what everyone else thought of (lying, body swaps, clones, floor is lava, shrinking, superpower ranks: see "Crowded premises").
4. **Build each survivor with the idea template below.** Gus must drive it.
5. **Check:** `python gus_story_intelligence/gus_story.py check "<title + premise + twist>"`, then judge every match by hand (see `ORIGINALITY.md`). Rejected ideas get a genuinely different alternative, not a renamed copy.
6. **Spread:** no category may take more than a quarter of a batch, and town-rule stories stay under a third.
7. **Add** accepted ideas to `story_db.json` (status `idea - awaiting approval`), then run `gus_story.py library`.

## The 12 categories

Each category has the engine that makes it funny. Use the engine, not just the label.

| category | the engine | example shape (not a premise) |
|---|---|---|
| Weird town situations | the town itself does something impossible and everyone treats it as normal | "The whole town has ___" |
| School comedy | a normal school event breaks in a way only Gus can make worse | teacher, test, drill, picture day |
| Family comedy | Gus vs a family habit (Mom's "we'll see", Dad's advice) | a household thing taken literally |
| Friendship stories | Gus and Nora (or Jax) are tested, then stronger | a pact, a move, a fight |
| Funny misunderstandings | Gus hears half a sentence and acts on all of it | overheard words, a wrong note |
| Impossible situations | one physics or logic law breaks for Gus only | a pocket, a clock, the ceiling |
| Unexpected adventures | a small errand turns into a cross-town quest | chasing, returning, delivering |
| Strange inventions | Nora builds it, Gus uses it wrong | a machine that does one thing too well |
| Social experiments | Gus tests a "simple" idea on the whole town | a vow, a chain, a dare to himself |
| Emotional comedy | a funny story with a real feeling underneath; the joke protects the feeling | family, loss of a thing he loves |
| Mystery & suspense | something is missing or strange; Gus investigates badly | a whodunit, a noise, a disappearance |
| Absurd everyday situations | the most normal moment of the day, stretched to absurdity | a queue, a vending machine, a door |

## Spark lists (also used by `gus_story.py seeds`)

**Kid moments** (the best source; ask the user for their own):
- picked last; the substitute teacher; the last slice of pizza; Mom's "we'll see"; the fire drill during a test
- falling asleep first at a sleepover; the snack stuck in the vending machine; a lost tooth; the class pet's weekend
- the school photo; the group project; waiting for the last bell; a note passed in class; a library book overdue
- the lost & found box; the line for the slide

**Places the engine has today:**
- school front, school hallway, cafeteria
- house driveway, bedroom, dining room
- park, playground, doctor's office, North Pole, maze, plain baseplate

**Things the engine can show today:**
- sink, pop out, launch, fly, fall from the sky
- grow wide, poof into a creature (turkey, pigeon, bugs, beetles, fireflies)
- crowds that follow, copy or leave; a giant creature; counters and signs; sparkles
- 20+ faces, held props

## Idea template (every idea in `story_db.json` has these)

- `title` (unique), `category`, `premise` (one paragraph)
- `opening` (first line and first picture: must show the situation)
- `conflict`, `twist`, `ending` (funny; usually a callback plus "best day ever" or trouble again)
- `characters` (4 named at most), `major_events` (3–5), `comedy` (which bible styles)
- `engine` (`has it` or `needs build: …`)
- `similarity_warnings`, `originality` (verdict and reason), `status`

## Crowded premises (from the competitor research): avoid as the main idea

- lies with a punishment (8+ Shorts on 6 channels)
- body swap; sneezing; living homework; "I'm bored"
- your name or number decides your fate; floating grades, ranks or numbers over heads
- sibling saves sibling from danger; clones or copies of yourself to escape something
- superpower ranks or tests; SCP monsters; romance and crush rules; gravity turning off at a set time
- shrinking when insulted; "floor is lava"; echoes that repeat what you mean; storms from pockets
- "which ___ would you choose?" choice prompts

GUS TOWN's own lie rule (episode 1) is canon. Follow-ups may use it, marked as "own continuity".
