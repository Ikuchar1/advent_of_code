#:project ../../shared/Aoc

// dotnet run 2026/day02/part2.cs            reads the Input
// dotnet run 2026/day02/part2.cs example    reads this Part's Example
using System.Transactions;

string[] lines = Aoc.ReadLines(args);

//convert to list of chars
char[] chars = lines[0].ToCharArray();

long answer = 0;

//part 1 plan:
//I wanna jsut have "roygbv" in a string. then we will loop thru it. when it gets to the end it will just loop back to front 
//each jump will go and increase the count. need to make sure the first R works correctly. if it starts on the color it is on it jsut adds 6 since it is forced to move to the NEXT. but we actually dont need to loop thru the moves.

//i is set to r right away

//part 2 thoughts:
//okay, so i should go and make a dict mapping each waypoint char to the freq of chars it has left in the string. so i just need to do this once. {r:3,y:1,...}
//then based on the thing im starting on. i will loop thru until the count of everything is 0. 
//since we start at r it will use all of the r's, then it goes to y's it has availble. so can we start i = 0 or something. then for each r that is availble add 6. then when it is at r:0 we check all of y's and we have a +5 (answer +6 (from red) - (1(distance to go from y to r)) then + 6 for each one. 


//ok convert string to dict
Dictionary<char, int> map = new Dictionary<char, int>
{
    { 'r', 0 }, { 'o', 0 }, { 'y', 0 }, { 'g', 0 }, { 'b', 0 }, { 'v', 0 }
};

foreach(char c in chars)
{
    //fast modern way to go and populate the map
    map[c] = map.GetValueOrDefault(c) + 1;
}

//start it at 0 (red)
int currCharIndex = 0;

//create order of waypoints
string waypointString = "roygbv";
char[] waypoints = waypointString.ToCharArray();

//get the count of waypoints left
int countLeft = map.Values.Sum();

char currChar = waypoints[currCharIndex];

printMap(map);

while(countLeft > 0)
{
    //print the current map
    printMap(map);
    
    //check if currChar still has a value > 0
    if(map[currChar] > 0)
    {
        //add 6 to score and subtract 1 freq from map
        answer += 6;
        map[currChar]--;
    } else
    {
        //go and move currChar to the next best one
        //if currCharIndex = 0 then move it to currCharIndex = 5, other wise just currCharIndex--
        if(currCharIndex == 0)
        {
            currCharIndex = 5;   
        } else
        {
            currCharIndex--;
        }

        //update the curr char
        currChar = waypoints[currCharIndex];

        //can i just subtract 1 from the score each time we do this? bc if we go from r -> y it is only 5
        answer--;
    }

    //update the count
    countLeft = map.Values.Sum();
}

void printMap(Dictionary<char,int> dict)
{
    foreach(var (key, value) in dict)
    {
        Console.WriteLine("Key: " + key + ", Value: " + value);
    }

    Console.WriteLine();
}

Console.WriteLine(answer);


