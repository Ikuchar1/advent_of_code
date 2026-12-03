#:property PublishAot=false

// Run from anywhere:  dotnet run 2026/dayNN/part1.cs            (uses input.txt)
//                     dotnet run 2026/dayNN/part1.cs example    (uses example1.txt)

// This file lives in <repo>/YYYY/dayNN/. Its Puzzle files live in <repo>/private/YYYY/dayNN/.
string dayFolder = (string)AppContext.GetData("EntryPointFileDirectoryPath")!;
string day = Path.GetFileName(dayFolder);                        // "dayNN"
string year = Path.GetFileName(Path.GetDirectoryName(dayFolder)!); // "YYYY"
string repoRoot = Path.GetFullPath(Path.Combine(dayFolder, "..", ".."));
string puzzleFolder = Path.Combine(repoRoot, "private", year, day);

// Pick the Example or the real Input.
bool useExample = args.Length > 0 && args[0] == "example";
string fileName = useExample ? "example1.txt" : "input.txt";
string[] lines = File.ReadAllLines(Path.Combine(puzzleFolder, fileName));

long answer = 0;

Console.WriteLine(answer);
