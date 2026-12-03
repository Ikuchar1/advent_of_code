---
name: grab-puzzle
description: Set up an AoC day - fetch the Puzzle text into private/YYYY/dayNN/puzzle.md, download the Input once, extract the Example, and create the C# Part file. Usage /grab-puzzle day 4 part 1
argument-hint: day <N> part <1|2> [year <YYYY>]
disable-model-invocation: true
allowed-tools:
  - Bash(python3 .claude/skills/grab-puzzle/fetch.py:*)
  - Read
---

# /grab-puzzle

Arguments: `$ARGUMENTS` (for example `day 4 part 1`). Year defaults to the current year; the user may add `year 2025`.

## Steps

1. Parse the day, part and optional year from the arguments. If day or part is missing, ask for it and stop.
2. Run from the repo root:
   ```
   python3 .claude/skills/grab-puzzle/fetch.py --day <N> --part <P> [--year <YYYY>]
   ```
   The script does all file work (never by hand):
   - **Part 1**: creates `YYYY/dayNN/part1.cs` from `templates/csharp/part.cs`, writes `private/YYYY/dayNN/puzzle.md` (`## Part 1`), downloads `input.txt` once, writes `example1.txt`.
   - **Part 2**: re-fetches the page and rewrites `puzzle.md` (now `## Part 1` + `## Part 2`), writes `example2.txt` (a copy of `example1.txt` if Part 2 has no new Example), copies `part1.cs` to `part2.cs` exactly.
   - Never overwrites `part1.cs`, `part2.cs`, `input.txt` or existing Examples. Skips the page request if `puzzle.md` already has that Part.
3. Report back in a few lines:
   - Which files were created.
   - Which code block became the Example (the script prints its index, the sentence before it and its first lines) and ask the user to check it against `puzzle.md`.
   - For Part 2: remind them `part2.cs` still reads `example1.txt`; they switch it to `example2.txt` themselves.
   - The run command: `dotnet run YYYY/dayNN/partP.cs example` (Example) or without `example` (Input).
4. Do not summarise or explain the Puzzle text unless asked. Do not start solving.

## If the script fails

- **Cookie missing or expired**: relay the script's instructions. Short version: log in at adventofcode.com, open browser DevTools -> Application (Chrome) or Storage (Firefox/Safari) -> Cookies -> `session`, copy the value into `.aoc-session` at the repo root (gitignored, shared with aoc_tiles, lasts about 30 days). Never ask the user to paste the cookie into the chat.
- **404**: the Puzzle is not unlocked yet. Do not retry in a loop.
- **Only Part 1 on the page** (Part 2 run): Part 1 is not solved on the site yet.

## Rules

- One run per invocation. Never retry automatically or fetch any other adventofcode.com URL.
- Never submit an Answer or touch `/answer` (a hook blocks it anyway).
- Never commit. Puzzle files live in the `private/` submodule; the user commits it when they want a backup.
