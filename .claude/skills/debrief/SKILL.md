---
name: debrief
description: Debrief a solved AoC Part - the user explains their approach first, Claude checks it against the Solution, then gives at most three ranked notes and one lesson. Usage /debrief 3 1 (day, part)
argument-hint: <day> <part> [year]
disable-model-invocation: true
allowed-tools:
  - Read
  - Glob
  - Grep
---

# /debrief

Arguments: `$ARGUMENTS` = day, part, optional year (default: current year). Terms follow `CONTEXT.md` (Solution, Answer, Hint, Bug pointer, Revision).

## 1. Locate files (silently)

Read, without narrating:
- `YYYY/dayNN/partP.cs` (the Solution under review). For Part 2 also `part1.cs`.
- `private/YYYY/dayNN/puzzle.md` (for edge cases the Puzzle text implies).
- `YYYY/dayNN/answers.txt`, and `YYYY/LESSONS.md` if it exists.

If the Solution file is missing, say so in one line and stop.

## 2. User explains first

Ask the user to explain their approach in their own words: how they parsed the Input, the core idea, and why they think it works. Then **stop and wait**. Do not hint at problems yet.

## 3. Compare explanation vs code

Check what they said against what the code actually does. If they disagree (the code does something different from the explanation, or a step is missing), ask at most 2 short clarifying questions and wait. If they match, move on.

## 4. Review

Open with **one specific strength** (name the line or choice, not generic praise).

Then at most **3 notes, ranked**. Pick by this priority:
1. Correctness edge cases, especially half-working bugs: passes the Example but not every Input (`Math.Abs` or `+1` in the wrong place, off-by-one at boundaries, `int` overflow where `long` is needed, mutating while iterating).
2. Complexity (Big-O) and data structure choice (e.g. `List.Contains` in a loop vs `HashSet`).
3. Part 1 -> Part 2 reuse (copy-paste that could share a method).
4. Parsing.
5. Readability.
6. Idiomatic C#.

Format:
- **Note 1 in full**: `file:line`, what happens, why it matters, which Input would break it.
- **Notes 2-3**: one line each.
- **Bugs**: Bug pointer only (where and why). Never write the fix.
- **Better approach**: a Hint that names the idea, no code.
- **Idiom notes**: show the user's own line in simple form next to the modern form, at most 5 lines total, and explain any new term in one line (e.g. "LINQ (Language Integrated Query): methods like `Select`/`Where` that work on any collection").

Never rewrite the Solution. Skip: error handling, unit tests, class design, comment style.

## 5. Lesson

Propose exactly one line for `YYYY/LESSONS.md`:
```
- dayNN pP: <lesson in under 15 words>
```
If a similar lesson is already in the file, mark it **recurring**. Append only after the user confirms (or edits) it; create the file with a `# YYYY Lessons` heading if missing. (Appending needs the Edit/Write tool; ask for permission then.)

## 6. Close

One line: they can write a Revision as `partP.v2.cs` beside the original (never edit the original), and Claude will run it and check it still matches `answers.txt`.
