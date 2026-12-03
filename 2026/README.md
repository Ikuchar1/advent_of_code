# AoC 2026 - C# / .NET 10

Each Part is a .NET 10 file-based app: a single `.cs` file, no `.csproj`.

## Layout

```
2026/dayNN/
  part1.cs       Solution for Part 1
  part2.cs       Solution for Part 2 (starts as a copy of part1.cs)
  part1.v2.cs    optional Revision after a Debrief (original stays untouched)
  answers.txt    "Part 1: ..." / "Part 2: ..."
```

Puzzle text, Input and Examples live in the private submodule: `private/2026/dayNN/{puzzle.md,input.txt,example1.txt,example2.txt}`. `Aoc.ReadLines(args)` finds them from the Part file's location, so it runs from any folder.

## Run

```bash
dotnet run 2026/day04/part1.cs            # Input
dotnet run 2026/day04/part1.cs example    # Example (part1 reads example1.txt, part2 reads example2.txt)
```

The file-finding lives in [`shared/Aoc`](../shared/Aoc/Aoc.cs), pulled in by `#:project ../../shared/Aoc` at the top of each Part file, so a Part file starts with `string[] lines = Aoc.ReadLines(args);`. `Directory.Build.props` at the repo root turns off Native AOT for these files.

New days are set up with `/grab-puzzle day N part P`.
