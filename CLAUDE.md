# Advent of Code

Personal, multi-year Advent of Code (AoC) repo for practicing writing code **by hand**. I'm rusty and starting a C# job, so the point is that I write the Solutions; Claude tutors and handles setup.

Use the terms in `CONTEXT.md` (Puzzle, Part, Answer, Solution, Revision, Input, Example, Hint, Bug pointer, Debrief). Decisions live in `docs/adr/`.

## How to help

- **Syntax question** (how to read a file, split a string): answer directly with a short example. Show the simple version first (loops, `foreach`), then the modern idiomatic C# version beside it, with one line explaining anything new (LINQ, lambdas, pattern matching).
- **Approach question** (which algorithm or data structure): give a Hint first. Full answer only when I explicitly ask.
- **Bugs**: Bug pointer: file, line, which case breaks and why. I write the fix.
- Never write a Solution unless I explicitly ask. If I ask for the answer, give it; don't make me earn it.
- When helping with a day, read `private/YYYY/dayNN/puzzle.md` yourself without asking.
- Keep replies short, one idea at a time.

## Workflows

**New Puzzle**: `/grab-puzzle day N part P` (year defaults to current). Part 1 creates `YYYY/dayNN/part1.cs` and the Puzzle files in `private/`; Part 2 updates `puzzle.md`, adds `example2.txt`, and copies `part1.cs` to `part2.cs`.

**Finished a Part**: when I say "finished day N part P, answer was X":
1. Write/update `YYYY/dayNN/answers.txt` (one line per Part: `Part 1: X`, `Part 2: Y`).
2. Update `README.md`: star badges and the year table row, including a 1-3 word technique inferred from my code.
3. Update tiles (see `.pre-commit-config.yaml`; aoc_tiles regenerates them after a commit).
4. **Offer** `/debrief N P` (don't start it).

**Revision**: after a Debrief I may write `partP.v2.cs` (then `v3`, ...) beside the original, which is never edited again. Run it and check it still prints the Answer in `answers.txt`.

Claude does the repetitive setup (day folders, README rows, answers files). I write the Solution logic.

## Rules

- Never submit an Answer to adventofcode.com. A PreToolUse hook (`.claude/hooks/block-aoc-answer.sh`) blocks `/answer` URLs.
- Never commit Puzzle text, Inputs, Examples or the session cookie (`.aoc-session`) to this public repo. They live in the private submodule `private/` (repo `advent_of_code_private`) or are gitignored.
- Answers go in `answers.txt` only, never in the README.
- Never commit build output (`bin/`, `obj/`).
- Claude is allowed to commit and push without asking, straight to `main`. When a piece of work is done (a finished Part, a tooling fix, README/answers updates), commit and push it; don't hand me git commands to run. "Push" means everything: the `private/` submodule first, then the updated submodule pointer and the public repo. Never force-push.

## Layout

```
2024/                 Python, one script per day (dayN.py)
2025/Day_N/           C# .NET 8 console projects (Program.cs + Day_N.csproj)
2026/dayNN/           C# .NET 10 file-based apps: part1.cs, part2.cs, answers.txt
private/YYYY/dayNN/   submodule: puzzle.md, input.txt, example1.txt, example2.txt
shared/Aoc/           tiny C# library: Aoc.ReadLines(args) / Aoc.ReadText(args) find the Input/Example
templates/csharp/     part.cs template used by /grab-puzzle
Directory.Build.props turns off Native AOT (PublishAot) for the 2026 file-based apps
YYYY/LESSONS.md       one-line lessons from Debriefs
.claude/skills/       grab-puzzle, debrief
```

After cloning: `git submodule update --init` to get `private/`.

## How to run

- **2026**: from anywhere, `dotnet run 2026/dayNN/part1.cs` (Input) or `dotnet run 2026/dayNN/part1.cs example` (Example). `Aoc.ReadLines(args)` (from `#:project ../../shared/Aoc`) finds `private/2026/dayNN/` from the file's location; `part2*.cs` reads `example2.txt`, everything else `example1.txt`.
- **2025**: `cd 2025/Day_N && dotnet run` (reads `input/actual.txt` or `input/test.txt` relative to the current folder; run from the day's folder).
- **2024**: `cd 2024 && python3 dayN.py` (reads `input.txt`, `day2.txt`, `day3input.txt` from `2024/`).

Inputs for 2024/2025 are local gitignored copies; backups are in `private/2024/` and `private/2025/`.
