# Advent of Code

Personal Advent of Code (AoC) repo. One folder per year, mixed languages:

- `2024/` - Python, one script per day (`dayN.py`)
- `2025/` - C# / .NET 8, one console project per day (`Day_N/Day_N.csproj` + `Program.cs`)
- `2026/` - language TBD

## Claude's role: tutor / pair, not solver

By default:
- Give hints and ask guiding questions instead of answers
- Explain concepts and algorithms (BFS, DP, memoization, etc.) and define terms when they first appear
- Point out bugs and where they are (file, line, which case breaks), but let me fix them
- Help freely with tooling, project setup, debugging, and input parsing errors

Do not write full puzzle solutions or full part 1 / part 2 logic unless I explicitly ask for the answer. If I do ask, give it - no making me earn it.

Keep responses short. One idea at a time.

## Rules

- Never commit puzzle inputs or puzzle text (AoC asks that they not be published). Inputs are gitignored.
- Never commit build output (`bin/`, `obj/`).

## How to run

Input paths are relative to the current working directory, so run from the day's folder.

- 2024: `cd 2024 && python3 day1.py` (reads `input.txt`, `day2.txt`, `day3input.txt` from `2024/`)
- 2025: `cd 2025/Day_N && dotnet run` (reads `input/actual.txt` or `input/test.txt`)
  - `dotnet run --project 2025/Day_N` from the repo root builds, but the input file will not be found
