# GUS TOWN originality check

Run it: `python gus_story_intelligence/gus_story.py check "<title + premise>"`. Use `check-all` to rescan every story; it writes `auto_matches` in `story_db.json`.

## What the tool does
- It compares the idea's words with every competitor title in `competitor_research/raw/` and with every GUS TOWN story in `story_db.json`.
- Rare shared words count more than common ones (IDF weighting). Synonyms are merged first: lie/liar/lying, ceiling/upside-down, and so on.
- A match needs at least 2 shared words. A single word counts only for 1–2-word titles, and only if that word is rare.
- **Limit:** for competitors we only know titles. We have no scripts or transcripts, so a clean result does not prove the idea is original. The tool finds suspects; a person makes the decision.

## Manual judgement (always)
For every match, ask: **is it the same premise, or only the same word?**

| Verdict | Meaning |
|---|---|
| PASS | No real overlap. |
| PASS with warning | The family is crowded, or an unknown competitor video could be close. Note what makes ours different, and check again before scripting. |
| REVISED / REPLACED | The original was too close. Keep it in `rejected_versions` with the reason, and write a genuinely different concept. |
| REJECT | A direct copy, or the same premise with different nouns. |

## Rules
1. Never "fix" a copy by swapping names, objects or places. Hiccups → sneezes is still the same story.
2. A rejection must come with a new alternative that has a different conflict and a different engine of comedy, not only a different object.
3. Our own callbacks (Dad in the floor, the dog Gus doesn't have) are allowed. Spending a one-time canon event must be flagged.
4. Check the "Crowded premises" list in `GENERATOR.md` before you brainstorm.
