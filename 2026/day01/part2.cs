#:project ../../shared/Aoc

// dotnet run 2026/day01/part2.cs            reads the Input
// dotnet run 2026/day01/part2.cs example    reads this Part's Example
using System.Globalization;

string[] lines = Aoc.ReadLines(args);

//convert all string values to ints
int[] nums = new int[lines.Length];
for(int i = 0; i < lines.Length; i++)
{
    nums[i] = int.Parse(lines[i]);
}

long answer = 1;

//original plan:
// use a hash map, and loop thru the list. every time we see a number we update that entry or add a new one and set it to 1 if we haven't see it before
//then we can do the sorting or just go thru with 3 max variables then multiply at the end. 

//part 2 plan:
//all i need to do is to switch the way we sort. can reuse the rest of the code

Dictionary<int, int> map = new Dictionary<int, int>();

//adding values to map
foreach(int num in nums)
{
    if (map.ContainsKey(num))
    {
        map[num]++;
    } else
    {
        map.Add(num, 1);
    }
}


//print out the map's keys and values
PrintMap(map);

//sort the list
//should we just use var for everything?? or should i have it be Dict<int,int>. or is it a list after this next line.
//explain this line. 
var sortedMap = map.OrderBy(pair => pair.Value).ToList();

for(int i = 0; i < 3; i++)
{
    long key = sortedMap[i].Key;
    Console.WriteLine(key);
    answer *= key;
}

Console.WriteLine(answer);


void PrintMap(Dictionary<int,int> map)
{
    //print out the map's keys and values
    foreach(var (key, value) in map)
    {
        Console.WriteLine(key + " : " + value);
    }
}