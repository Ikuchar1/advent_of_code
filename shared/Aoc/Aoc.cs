// Finds and reads the Puzzle files for the Part file that is running.
//
// A Part file lives in      <repo>/YYYY/dayNN/part1.cs
// its Puzzle files live in  <repo>/private/YYYY/dayNN/
public static class Aoc
{
    // Every line of the Input (or Example), as an array.
    public static string[] ReadLines(string[] args) => File.ReadAllLines(FindFile(args));

    // The whole Input (or Example) as one string, for puzzles that are not line-based.
    public static string ReadText(string[] args) => File.ReadAllText(FindFile(args));

    static string FindFile(string[] args)
    {
        // The .NET 10 file-based runner tells us which .cs file it started.
        string partFile = (string)AppContext.GetData("EntryPointFilePath")!;   // .../2026/day04/part2.cs
        string dayFolder = Path.GetDirectoryName(partFile)!;                   // .../2026/day04
        string day = Path.GetFileName(dayFolder);                              // "day04"
        string year = Path.GetFileName(Path.GetDirectoryName(dayFolder)!);     // "2026"
        string repoRoot = Path.GetFullPath(Path.Combine(dayFolder, "..", ".."));
        string puzzleFolder = Path.Combine(repoRoot, "private", year, day);

        // part2.cs and part2.v2.cs are Part 2; everything else is Part 1.
        int part = Path.GetFileName(partFile).StartsWith("part2") ? 2 : 1;

        // "example" reads this Part's Example; otherwise read the real Input.
        string fileName = args.Contains("example") ? $"example{part}.txt" : "input.txt";

        string path = Path.Combine(puzzleFolder, fileName);
        if (!File.Exists(path))
        {
            Console.Error.WriteLine($"Missing Puzzle file: {path}");
            Console.Error.WriteLine($"Run /grab-puzzle day {int.Parse(day[3..])} part {part} to create it.");
            Environment.Exit(1);
        }
        return path;
    }
}
