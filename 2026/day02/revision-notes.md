# Day 2 Part 2: ideas for a future `part2.v2.cs`

From the Debrief. Not implemented yet; `part2.cs` stays as is.

## Better approach

- Don't loop once per instruction. Walk the colors in the order the robot visits them (r, then v, b, g, y, o).
- For each color with a count > 0: `answer += count * 6`, then keep the `-1` per shift trick for each color step you walk past.
- At most six "visit a color" steps instead of one pass per instruction.

## Fixes from the Debrief notes

1. Remove `printMap(map)` from inside the loop (line 55). Console output per iteration dominates the runtime.
2. Track `countLeft` by decrementing it next to `map[currChar]--` instead of `map.Values.Sum()` every pass (line 83).
3. Replace the wrap-around `if`/`else` (lines 67-73) with modulo: `currCharIndex = (currCharIndex + 5) % 6;`

Check: the v2 must still print the Part 2 Answer in `answers.txt`.
