#:project ../../shared/Aoc

// dotnet run 2026/day02/part1.cs            reads the Input
// dotnet run 2026/day02/part1.cs example    reads this Part's Example
using System.Transactions;

string[] lines = Aoc.ReadLines(args);

//convert to list of chars
char[] chars = lines[0].ToCharArray();

long answer = 0;

//part 1 plan:
//I wanna jsut have "roygbv" in a string. then we will loop thru it. when it gets to the end it will just loop back to front 
//each jump will go and increase the count. need to make sure the first R works correctly. if it starts on the color it is on it jsut adds 6 since it is forced to move to the NEXT. but we actually dont need to loop thru the moves.

//i is set to r right away


int i = 0;

string waypointString = "roygbv";
char[] waypoints = waypointString.ToCharArray();

for(int j = 0; j < chars.Length; j++)
{
    char currChar = waypoints[i];
    char nextWaypoint = chars[j];
    Console.WriteLine("Current Char: " + currChar);
    Console.WriteLine("Next Waypoint: " + nextWaypoint);

    //loop until the curr char == nextwaypoint
    
    //check if currChar == nextwaypoint rightaway
    if(currChar == nextWaypoint)
    {
        answer += 6;
        //Console.WriteLine("ADDED 6 to score");
    } else
    {
        //while curr char != next waypoint: answer++ & i ++
        while(currChar != nextWaypoint)
        {
            i++;
            answer++;

            //check if i needs to look around.
            if (i >= waypoints.Length)
            {
                i -= waypoints.Length;
            }

            currChar = waypoints[i];
            //Console.WriteLine("ADDED 1 to score");
            //Console.WriteLine("Current char: " + currChar);
        }
    }

    Console.WriteLine("Next Calculated Score: " + answer);
    Console.WriteLine();

}


Console.WriteLine(answer);


