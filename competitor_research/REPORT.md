# GUS TOWN: competitor research report

Date: 2026-12-16. Covers 11 channels. Research stopped at the user's request before full video viewing was possible.

## How to read this report

Every claim is tagged:

- **[V] Verified:** seen directly in data collected on 2026-12-16: channel lists, titles, subscriber counts YouTube showed, long-video view counts, channel descriptions, or still frames.
- **[A] Assumption:** my interpretation of verified data. Treat it as a hypothesis to check, not a fact.

### What was collected [V]

| source | what it gives | coverage |
|---|---|---|
| Channel Shorts and Videos lists (`raw/<channel>_shorts.json`, `_videos.json`) | every title and its order; view counts for **long videos only** | all 11 channels (Ashyyy's Shorts and MICA's videos are capped at the newest 400) |
| Channel page | subscriber count (where shown), description | subscriber count shown for 6 of 11 |
| Still frames (`raw/videos/<id>/`, boards in `raw/boards/`) | the cover image plus YouTube's 3 automatic stills (at about 25%, 50% and 75% of the video) | 63 Shorts, 4–6 per channel (`candidates.json`) |

### What is missing, and why

- **Shorts view counts: not collected.** So this report **cannot say which Shorts are each channel's most successful.** The Shorts studied were chosen for **relevance to GUS TOWN and to show each channel's main format**, not because they are the most popular. Long-video view counts are real, but only 7 channels post long videos.
- **Transcripts and audio: not collected.** YouTube asked this computer to sign in to prove it was not a bot. I did not sign in. **No narration, dialogue, voice style, music or sound effects were analysed.**
- **Pacing, hooks, cut rhythm and endings: not analysed.** Three or four frames per video can't show these. Detailed pacing and dialogue analysis is **incomplete for every channel.**
- **Every studied Short counts as "partly accessible":** the frames were reachable, the video, captions and stats were not. No video was fully viewed.

---

## 1. Summary ranking: relevance to GUS TOWN

GUS TOWN is: a recurring kid hero (Gus) in a blocky Roblox world, "In this town…" weird-rule stories, comedy first, narrated by Gus in first person, with a recurring cast (Nora, Dad, Mom, teacher, Jax).

Relevance is scored on four things: **same format** (weird-rule town stories), **same audience feel** (kid-friendly comedy and adventure), **recurring characters**, and **proven reach in that format**. Subscribers count only as a tiebreaker.

| rank | channel | format (main) | subscribers [V] | why it ranks here |
|---|---|---|---|---|
| 1 | **Ashyyy** (@Ashyyy-) | Roblox town stories with a recurring hero | 976K | Only channel with a recurring main kid in almost every Short [V], the same idea as Gus. Short comedic school, home and town premises [V]. Its "In This Town…" long video has 890K views [V]. The closest model and the most direct competitor. |
| 2 | **AuraRoblox** (@AuraaRobloxx) | Roblox town stories (weird rules + danger and rescue) | not shown | Description: "the weirdest roblox towns you'll ever see" [V]. Kid-scale rule stories, high-polish animation [V]. Same audience and format. |
| 3 | **TeamDeam** | Roblox town stories | not shown | 49 of 167 Shorts titled "In This Town/World/School…" [V]. Its "In This Town" compilation has 1.2M views [V], the highest verified view count in the set. Rules are about identity (name, number, letter) [V]. |
| 4 | **Jenitsuu** | Roblox town stories | 1.25K | 20 of 29 Shorts are "In this town…" [V]. Small channel, but its premise list overlaps GUS TOWN the most, including "every lie you tell comes true" [V]. |
| 5 | **disnats** (@disnats67) | Roblox animation, rule and fable stories | 145K | Cartoony custom style, rules shown as on-screen objects [V]. "In this Town" compilations (66K) [V]. A second, unrelated animal-facts series [V]. |
| 6 | **SpokStories** | Roblox storytelling (fantasy, SCP horror) | not shown | 13 of 46 titles use "In This Town…" [V], but most content is SCP monsters and fantasy creatures [V]. Darker tone than GUS TOWN. |
| 7 | **Flupzzy** (@fluppzzyy) | Roblox storytelling (emotional "In this world…" + horror) | not shown | Some "In this world…" rule stories [V], plus a strong horror strand [V]. Different tone. |
| 8 | **MikooYT** (@MikoWorldStories) | Roblox storytelling (school romance, slice of life) | 71.1K | Cute, polished, solo-made animation [V]. Romance and school drama, not weird rules [V]. |
| 9 | **Robokenn** (@robokenn) | Roblox storytelling (romance, "why did this girl…") | not shown | Recurring boy character [V], but a romance and question format [V]. |
| 10 | **JT Roblox Stories** (@JTRoStories) | Roblox storytelling (romance, monster-girl) | 3.28K | 8 Shorts only, mostly romance [V]; one "In This Town" meme Short [V]. |
| 11 | **MICA ROBLOX** (@micaroblox22) | Text-to-speech stories and group-chat stories over gameplay | 550K | Not animation: a story read by a computer voice over slime or parkour gameplay [V]. Big, but a different product. |

---

## 2. Content format classification

Classified from titles across each channel's full Shorts list, plus the frames. A channel can fit more than one format. The main one is in bold.

| channel | Roblox storytelling | Roblox town stories | Roblox comedy | Roblox group chat stories | Roblox animation | Other |
|---|---|---|---|---|---|---|
| Ashyyy | ✓ | **✓** | ✓ | | ✓ | |
| AuraRoblox | ✓ | **✓** | ✓ (some) | | ✓ | |
| TeamDeam | ✓ | **✓** | | | ✓ | "Which would you choose?" prompts [V] |
| Jenitsuu | ✓ | **✓** | | | ✓ | Roblox dev and AI tool Shorts [V] |
| disnats | ✓ | ✓ | | | **✓** | **Animal facts series** [V] |
| SpokStories | **✓** | ✓ | | | ✓ | SCP horror |
| Flupzzy | **✓** | ✓ | | | ✓ | Horror |
| MikooYT | **✓** | | ✓ (some) | | ✓ | Romance |
| Robokenn | **✓** | | | | ✓ | Romance |
| JT Roblox Stories | **✓** | ✓ (1 Short) | | | ✓ | Romance |
| MICA ROBLOX | ✓ | | | **✓** | | **Text-to-speech story over slime ASMR and parkour gameplay** |

Title evidence [V]:
- "In this town/world/school" in Shorts titles: TeamDeam 49/167, Jenitsuu 20/29, SpokStories 13/46, Flupzzy 3/20, Robokenn 3/44, AuraRoblox 2/133, JT 1/8, disnats 1/77, Ashyyy 0/400, Miko 0/31, MICA 0/70.
- Rule wording ("every…", "if you…", "never…", "your…"): AuraRoblox uses it a lot (27/133), mostly without "In this town" ("If You're Left UP On The Seesaw, You Never Come DOWN").
- MICA's long videos are labelled "ROBLOX TEXT TO SPEECH" and "Emoji Groupchat Conversations" [V].

---

## 3. Individual analysis of all 11 competitors

Each section covers: **verified facts**, **what the frames show**, **title and thumbnail pattern**, **characters**, **visual storytelling**, **assumptions**, and **gaps**. Frame boards: `raw/boards/<handle>.jpg`.

### 3.1 Ashyyy (@Ashyyy-): relevance #1

**Verified**
- 976K subscribers. Description asks for animators and programmers and gives a business email.
- 400+ Shorts (the list was capped at 400) and 17 long videos.
- Top long videos:
  - "I'm The Only Human Left In This World.. (Roblox)": 1.0M
  - "In This Town, All The Kids Disappeared.. Except Me! (Roblox)": 890K
  - "My Mom Is The Most Wanted Person In My Town.. (Roblox)": 561K
  - All about 25 minutes long.
- Shorts titles are very short: a median of 3 words, emoji on 387/400, no hashtags. Examples: "Grades Are Money! 💸", "Final Sneeze 💥", "Alive Homework 🖋️", "Sibling Warfare 😂".
- Frames (6 Shorts):
  - The same main character in every one: a yellow classic-noob head, brown hair and a gold crown.
  - The classic Roblox noob colours (yellow, blue, green) are used as a look.
  - School, home and town sets.
  - Big readable text props: "FREE", "TEN PERCENT OF EVERY POINT", "NEWS", a "LEAVES?" note.
  - One-word captions in white with a dark outline.

**Characters:** a recurring crowned hero, plus side characters (a red-haired girl, a teacher, a grandma) [V: seen across frames]. Whether those side characters recur by name is **not verified**.

**Visual storytelling [V]:** the rule or situation is written on a prop or sign in frame ("TEN PERCENT OF EVERY POINT"). The hero is always medium or close and facing the camera. Bright, flat colours.

**Assumptions [A]**
- The crowned kid gives viewers a "this is that channel" signal in the feed. That is probably part of why the channel grew.
- The 2–3-word titles suggest that the thumbnail and the first second, not the title, do the selling.

**Gaps:** no Shorts views, no narration or dialogue, no pacing.

### 3.2 AuraRoblox (@AuraaRobloxx): relevance #2

**Verified**
- Description: "the weirdest roblox towns you'll ever see 🤯 … animated Roblox stories: towns with the strangest rules…".
- 133 Shorts, no long videos. Subscriber count not shown.
- Titles:
  - Long, about 9 words; 131/133 have at least one ALL-CAPS word; 114 end with an emoji (mostly 😱).
  - A repeated series pattern: "His Sister SAVED Him From The ___" (Arcade GAME, CROWS, GENIE, CAR CRUSHER…).
  - Rule-as-danger titles: "If Your Laser Tag Vest Hits ZERO, You DISAPPEAR 😱", "Never Talk Into The Playground TUBE After DARK 😱".
  - A little comedy: "He Escaped DETENTION Using A Cardboard COPY Of Himself 😂".
- Frames (6 Shorts):
  - The most polished animation in the set: custom expressive faces (a wide screaming mouth, big eyes) and detailed park, street and school sets.
  - Strong dark-vs-light contrast, and props like a giant slime monster and laser-tag gear.
  - One-word captions with a coloured keyword ("every **KID**", "a red **DOT**").

**Characters:** recurring sibling pairs seem implied by the "His Sister SAVED Him" titles [V titles]. Whether they are the same two characters each time is **not verified**.

**Visual storytelling [V]:** close-ups for fear and emotion, wide shots for the danger, and the rule object (vest counter, seesaw) shown big.

**Assumptions [A]:** the formula looks like kid-world danger, then a sibling rescue (mild thriller plus a warm ending). Comedy is a side flavour.

**Gaps:** no views, no narration, no pacing.

### 3.3 TeamDeam: relevance #3

**Verified**
- Description: "I make videos. Goal: 100M views".
- 167 Shorts and 10 long videos. The long videos are "In This Town Roblox Stories Compilation" #1–#6 (#1: 1.2M, #6: 618K, #2: 450K).
- Titles:
  - About 8 words; ellipsis endings ("…"); hashtags on 164/167 (#roblox #robloxstory #usa); no emoji.
  - Rules about identity: "Your Name Decides How Hot You Are…", "Your Number Shows How Strong You Are…", "In This Town, You Can Only Love Someone With the SAME First Letter…".
  - Choice prompts: "Which Hat Would You Choose In This World?".
- Frames (6 Shorts):
  - Floating name labels and numbers above characters ("Zack", "Gerald", "AL", a "1").
  - Bright outdoor sets, classic avatars, one-word captions.
  - Medium-budget look.

**Characters:** named per story and shown on screen by floating labels [V]. A recurring hero is **not seen**.

**Visual storytelling [V]:** the rule is made visible as a label over each head.

**Assumptions [A]:** the compilation views (1.2M) suggest the "In This Town" format also works as long viewing, stitched from Shorts.

**Gaps:** no Shorts views, no narration, no pacing.

### 3.4 Jenitsuu: relevance #4

**Verified**
- 1.25K subscribers. Description: "I make Roblox stories".
- 29 Shorts and 1 long video (a compilation, 62 views).
- 20/29 Shorts are "In this town…":
  - "In this town, every lie you tell comes true", "In this town, You can't lie", "In this town, don't get insulted or you shrink".
  - "In This Town, Everyone Has a Power Rank From F to S… But My Rank Break…".
- The channel also has "huss" meme Shorts and Roblox-dev and AI-tool Shorts.
- Frames (6 Shorts):
  - Classic blocky avatars and simple street, bedroom and classroom sets.
  - Rule systems shown as objects or UI: F→SSS rank stones, "+1" coins, a "?" cap.
  - One-word captions in white.

**Visual storytelling [V]:** the rule becomes a game-like UI element (rank, coins).

**Assumptions [A]:** an early-stage creator testing many rule premises. Useful mainly as a map of which premises are already taken.

**Gaps:** no views, no narration, no pacing.

### 3.5 disnats (@disnats67): relevance #5

**Verified**
- 145K subscribers. Description: "I make Roblox animations every day…".
- 77 Shorts and 4 long videos:
  - "In this Town Roblox Stories Compilation" Part 3: 66K; Part 2: 17K.
  - "I Spent 3 Nights In A HAUNTED Cabin With My CRUSH": 430.
- Titles: short (about 6 words), emoji on 53/77. Fable-like premises: "Never Point a Mirror at the Sky 🪞", "Echo Repeats What You Mean 🦻", "Memory Market 📝", "Lie Number 🤥", "Cookie Thief 🍪".
- A separate series of animal-facts Shorts: "Why Tigers Choose To Be Alone", "Spiders Can Fly Using Electricity…".
- Frames (6 Shorts):
  - Very cartoony custom faces (big yellow heads, smug eyes) and warm colours.
  - On-screen text for rules ("JUNO", "1ST PLACE", "1,000", floating numbers).
  - Crowd scenes (a full gym); a gorilla kid character.

**Assumptions [A]:** the strong, recognisable art style could be the channel's main brand asset. The animal series looks like a second audience test.

**Gaps:** no Shorts views, no narration, no pacing.

### 3.6 SpokStories: relevance #6

**Verified**
- Description: "Short stories and animations!".
- 46 Shorts and 3 long videos ("They Made Me D-Class Because I'm Too Lucky (Full Story)": 161K).
- Titles:
  - SCP monster-rule premises: "Nobody Is Allowed to BLINK at SCP-173!", "Pick 2 SCPs, The Rest HUNT You 😱".
  - Fantasy creatures: "Everyone HATCHES a Dragon on Their 10th Birthday 🐉".
  - Some "In This Town…": "In This Town, Your Gravestone Knows Your Fate", "iIn This Town, At 100 Lies There is a MONSTER 😱".
- Frames (6 Shorts):
  - **Full-sentence captions** in two colours ("hollow just **smiled**."), not one word at a time.
  - Many creature models (phoenix, griffin, dragons, SCP figures) and floating islands.
  - Cinematic dark lighting and effects (fire, glow).

**Assumptions [A]:** horror and fantasy fans are the audience. The tone is darker and more "lore" than GUS TOWN.

**Gaps:** no Shorts views, no narration, no pacing.

### 3.7 Flupzzy (@fluppzzyy): relevance #7

**Verified**
- Description: "I make animation… goal:100k subs".
- 20 Shorts.
- Two strands:
  - "In this world…" emotional rule stories: "In This World, Everyone Could See How Many People Hated You!", "Everyone has a GRADE on their Head…".
  - Horror: "That's Not My Mom", "Skinwalker mimics her mom… 😱".
- Frames (6 Shorts):
  - Full-sentence captions ("he stood between the bullies and the boy").
  - Big floating numbers or grades over heads (A+, 75,509, 5000).
  - Dark, moody lighting; a dark hallway horror look.

**Assumptions [A]:** the emotional payoff (bullies, sacrifice) looks like the selling point, not comedy.

**Gaps:** no views, no narration, no pacing.

### 3.8 MikooYT (@MikoWorldStories): relevance #8

**Verified**
- 71.1K subscribers. Description: "Every animation on this channel is made by me, from the story and the characters to the faces and every scene."
- 31 Shorts.
- Two title styles:
  - Object titles with emoji: "The Floating Island 🏝️", "The Cracked Locker 😭".
  - Shouted romance titles: "I accidentally became her BOYFRIEND!!🥀".
- Frames (6 Shorts):
  - A soft, bright, cute style with custom blush faces and pastels.
  - Big readable signs ("IT'S YOU", "FRONT ROW $5").
  - One-word captions; emotional face close-ups.

**Assumptions [A]:** a slice-of-life school romance brand. Shows a solo creator can grow on art style and warmth.

**Gaps:** no views, no narration, no pacing.

### 3.9 Robokenn (@robokenn): relevance #9

**Verified**
- Description: a one-person team using Roblox Studio ("I write every story, build…").
- 44 Shorts and 1 long video ("In This Town Roblox Animation Stories Compilation": 2.6K).
- Question titles: "Why Does This Girl Turn Into A Magnet When She's Angry? 😳", "Why Is This Vampire Scared Of Blood?". Also emotional ones: "In This World, Your Shadow Disappears When Nobody Cares About You 🥺".
- Frames (6 Shorts):
  - A recurring boy (blue shirt, round glasses, black bandana hair) and anime-style blushing girls.
  - Phrase captions with orange highlight words ("BUT WHAT HAPPENS", "TURNED RED").
  - Letterboxed with black bars.

**Assumptions [A]:** the question title ("Why does…?") is the hook device. The ending answers it.

**Gaps:** no views, no narration, no pacing.

### 3.10 JT Roblox Stories (@JTRoStories): relevance #10

**Verified**
- 3.28K subscribers. 8 Shorts, no long videos.
- Romance and monster-girl titles: "This Girl BIT Me In Class 🧛‍♀️", "Don't Lie To The WITCH 🐸". Plus "DONT HUSS! In This Town 🏃…".
- Frames (5 Shorts):
  - Anime-style faces (blush, glowing eyes) and dark lighting.
  - One-word captions with red highlights ("HUMAN"); a cat character and a frog.

**Assumptions [A]:** a young channel. Little to learn yet beyond the anime face style.

**Gaps:** no views, no narration, no pacing.

### 3.11 MICA ROBLOX (@micaroblox22): relevance #11

**Verified**
- 550K subscribers.
- 70 Shorts ("Roblox Story Part N | Slime ASMR / Parkours Roblox ASMR") and 400+ long videos.
- Top long videos:
  - "A Billionaire In Roblox Pretended To Be A Bacon…": 420K
  - "My Cousin Framed Me…": 411K
  - "TEXT To Speech Emoji Groupchat Conversations…": 261K
  - All 40–60 minutes long.
- Frames (4 Shorts):
  - A split screen: slime-ASMR or obby-parkour gameplay, with Roblox avatar stickers labelled with names (Austin, Melanie, Hannah).
  - The story is in caption bubbles. No staged animation.

**Assumptions [A]:** a text-to-speech story is the product and the gameplay keeps eyes on screen. It competes for the same young Roblox viewers, but it isn't a model for an animated hero channel.

**Gaps:** no Shorts views, no narration (text-to-speech voice not heard), no pacing.

---

## 4. Thumbnails, titles, characters and visual storytelling: across channels

### Thumbnails and covers [V, from 63 cover images]
- Nearly every cover is a single character, close or medium, facing the camera, with a strong expression (shock, smug, crying, screaming).
- The cover is usually a frame from the video with the caption word still visible ("driveway.", "contest", "newspaper"), not a separately designed poster. Exception: some AuraRoblox and Ashyyy covers have staged props.
- The rule object or label is in the cover when there is one: floating names (TeamDeam), rank stone (Jenitsuu), "FREE" box (Ashyyy), "A+" grade (Flupzzy), laser-tag vest (AuraRoblox).

### Titles [V, from all listed titles]
Five title formulas appear:
1. **"In this town/world, [rule]…"**: TeamDeam, Jenitsuu, SpokStories, Flupzzy.
2. **The rule stated as danger, no "In this town"**: AuraRoblox ("If You're Left UP On The Seesaw, You Never Come DOWN 😱"), SpokStories ("Nobody Is Allowed to…").
3. **2–3-word label + emoji**: Ashyyy ("Grades Are Money! 💸"), disnats ("Cookie Thief 🍪"), MikooYT ("The Locked Tent 🔒").
4. **A question**: Robokenn ("Why Did My Crush…?").
5. **First-person event**: JT ("This Girl BIT Me In Class"), MikooYT ("I accidentally became her BOYFRIEND!!").

### Characters [V]
- **A recurring main character is rare.** Only Ashyyy clearly has one in every studied Short. Robokenn's boy recurs across its studied Shorts.
- Other channels invent new characters per story, sometimes named on screen (TeamDeam).
- Faces: custom expressive faces (AuraRoblox, disnats, MikooYT, JT, Robokenn) vs classic Roblox faces (Ashyyy, Jenitsuu, TeamDeam).

### Visual storytelling [V]
- **The rule is made visible** in almost every rule channel: floating labels, numbers, grades, ranks, signs, counters.
- **Captions:** one word at a time (Ashyyy, AuraRoblox, Jenitsuu, TeamDeam, disnats, MikooYT, JT) vs full sentences (SpokStories, Flupzzy) vs short phrases with highlighted words (Robokenn).
- **Lighting:** bright and flat (Ashyyy, TeamDeam, MikooYT) vs cinematic and dark (SpokStories, Flupzzy, JT, AuraRoblox's danger scenes).

---

## 5. Common storytelling patterns

From titles and frames only. How they play out in time is **not verified**.

1. **One impossible rule, stated up front** (in the title, often also on screen) [V in titles].
2. **The rule as a visible object or number** (label, counter, rank, grade, sign) [V in frames].
3. **A personal stake for the main character**: the rule hits "me", "my sister", "my crush" [V in titles].
4. **Danger then rescue** (AuraRoblox's sibling saves) and **underdog flips** ("I got the rotten one", "My Rank Break…") [V in titles]. How these resolve on screen is [A].
5. **Series formats** that repeat a title template: "His Sister SAVED Him From The ___", "Which ___ Would You Choose?", "Roblox Story Part N" [V].
6. **Compilations** of rule Shorts as long videos reach the biggest verified numbers: TeamDeam 1.2M, Ashyyy 890K, disnats 66K [V]. That they are made from Shorts is [A], based on the titles.

## 6. Different storytelling approaches by competitor

| channel | approach (one line) | basis |
|---|---|---|
| Ashyyy | A recurring hero in quick, everyday-life rule comedies told with props and signs | V titles + frames |
| AuraRoblox | Kid-world danger rules, a mild thriller with a sibling or pet rescue and polished cinematography | V titles + frames; formula [A] |
| TeamDeam | Identity rules (name, number, letter) shown as floating labels; high volume plus compilations | V |
| Jenitsuu | Many quick "In this town" premises; rules as game UI (ranks, coins) | V |
| disnats | Fable-like rule tales in a strong cartoon style; a separate animal-facts series | V |
| SpokStories | SCP and fantasy lore told with full-sentence captions and cinematic effects | V |
| Flupzzy | Emotional "In this world" rules plus horror; numbers over heads | V |
| MikooYT | Cute school romance and slice of life; emotional close-ups and signs | V |
| Robokenn | Romance "why does this girl…?" questions; talk-to-camera framing | V |
| JT Roblox Stories | Romance and monster-girl encounters; anime faces, dark lighting | V |
| MICA ROBLOX | A text-to-speech story read over satisfying or gameplay footage, in multi-part series | V |

---

## 7. Originality check: where GUS TOWN overlaps

### Our first episode's premise is crowded [V]
Rules about lying appear in at least 8 Shorts across 6 channels:
- Jenitsuu: "every lie you tell comes true", "You can't lie"
- TeamDeam: "Every LIE to Your Crush Shrinks You…", "If You Lie You Become An Animal…", "You Can Only Lie 5 Times…"
- SpokStories: "At 100 Lies There is a MONSTER"
- disnats: "Lie Number 🤥"
- JT Roblox Stories: "Don't Lie To The WITCH"
- Robokenn: "His Lies Became Monsters…"

Gus's "Liar Liar FLOOR" (lies sink you into the floor) is a different mechanic, but "lie = punishment" is a known premise.

### Ideas teased in our channel description also overlap [V]
- **Body swap:** TeamDeam's "Once a Year, You SWAP Bodies With Your Crush…".
- **Sneezing:** Ashyyy's "Final Sneeze 💥" and "Wedding Sneeze 🤧".
- **Homework:** Ashyyy's "Alive Homework 🖋️".
- **Boredom:** Ashyyy's "Im Bored 🥱".

### Gaps no competitor clearly fills [A, based on the titles and frames collected]
- **A goofy, over-confident hero who wins by accident and narrates in first person.** Ashyyy has a recurring hero, but its titles don't show a "loser who wins the dumb way" personality. Gus's personality is the differentiator.
- **A recurring ensemble.** No studied channel shows a stable named cast (best friend, rival, parents, teacher) across episodes.
- **A catchphrase and callback ending** ("Best day ever."). No title or frame shows a channel catchphrase.
- **Comedy-first weird rules.** AuraRoblox, SpokStories and Flupzzy lean toward danger, horror or tears. Comedy rule stories are less crowded.

---

## 8. Recommendations for GUS TOWN's creative direction

These are recommendations [A], built on the verified patterns above. They are not proven to work.

1. **Make Gus the brand, like Ashyyy's crowned kid.** Keep his look identical in every video and cover (teal hoodie, red cap, glasses). Put his face on every cover, close and facing the camera with a big expression. That's the cover pattern across all channels [V].
2. **Compete on character, not premise.** Lie, swap and sneeze rules are already taken [V]. The difference should be how Gus breaks the rule: an accidental loophole, a dumb win, "Best day ever."
3. **Keep "Liar Liar FLOOR", but lead with the floor.** The sinking-into-the-floor image is the new part. The title and cover should show the floor, not the lie (e.g. Gus up to his neck in the hallway floor).
4. **Swap the teaser ideas in the channel description** (body swap, sneezing, homework) for fresher rules, since those already exist on Ashyyy and TeamDeam [V].
5. **Show the rule on screen.** Every rule channel makes the rule visible [V]: a counter, a sign, a meter. Each Gus episode should have one clear rule object (e.g. a "lie meter" on the floor).
6. **Use the recurring cast as the edge.** Nora, Jax, Dad, Mom and the teacher in many episodes give viewers relationships to follow. No studied competitor shows this [A].
7. **Stay comedy-first and kid-friendly.** Leave horror and romance to SpokStories, Flupzzy, JT and Robokenn. Darker tones would put GUS TOWN up against stronger channels in those lanes.
8. **Pick a title format and keep it**, e.g. "In This Town, ___… 😂" or a 2–3-word label plus emoji like Ashyyy. Test both. Which works better is unknown until we have our own data.
9. **Plan compilations from the start.** The largest verified numbers in this research are "In This Town" compilations (1.2M, 890K) [V]. After 10–15 Gus episodes, a compilation is cheap to make.
10. **Check the gaps in this research when YouTube access works again:** Shorts view counts (which Shorts actually win), the narration style of the top 3 competitors, and their hook timing.

---

## Files

- `REPORT.md`: this report
- `notes_visual.md`: per-channel frame notes
- `inventory.md`: per-channel list summary (subscribers, counts, top long videos, recent titles)
- `candidates.json`: the 63 Shorts studied, by channel
- `raw/boards/<handle>.jpg`: frame boards (one row per studied Short, same order as `candidates.json`)
- `raw/videos/<id>/`: cover image and stills per Short
- `raw/<handle>_shorts.json`, `raw/<handle>_videos.json`: full channel lists as collected
- `study_video.py`, `scrape_popular.py`: collection tools (`scrape_popular.py` was never run; it was blocked as unauthorised access)
