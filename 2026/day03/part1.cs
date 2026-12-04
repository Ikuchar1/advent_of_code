#:project ../../shared/Aoc

// dotnet run 2026/day03/part1.cs            reads the Input
// dotnet run 2026/day03/part1.cs example    reads this Part's Example
using System.Diagnostics.CodeAnalysis;

string[] lines = Aoc.ReadLines(args);

long answer = 0;


//part 1 starting thoughts. can we start at the smallest like a 2x2? in this 2x2 each square is a tree. then we like put that over the actual grid we have and move it to every single possible spot
//then for each one where the test grid matches we increase answer
//once we go thru the 2x2 we go to 3x3 and do the same time. and it goes until NxN or until it reaches the max rows/columns(im assuming the grid we are dealing with are perfect squares yes the input is 140x140 or something)
//when comparing should i 

//have to convert the array of strings to char array
char[][] grid = new char[lines.Length][];

for (int r = 0; r < lines.Length; r++)
{
    grid[r] = lines[r].ToCharArray();
}

//loop from 2x2 to NxN
for(int N = 2; N <= grid.Length; N++)
{
    
    //create the example grid for this size
    char[][] exampleGrid = createExampleGrid(N);

    //loop thru every possible spot the example grid fits in
    for(int r = 0; r <= grid.Length - N; r++)
    {
        for(int c = 0; c <= grid[r].Length - N; c++)
        {
            //compare the two at (r,c) if equal then add one to score
            bool isSquare = doesGridContainSquare(grid, exampleGrid, r, c);
            if (isSquare)
            {
                answer++;
            }
        }
    }

}



// for(int i = 2; i < 6; i++)
// {
//     createExampleGrid(i);
//     Console.WriteLine();
// }

Console.WriteLine(answer);






//Functions Below


//need a function that will compare two grids and see if ther are equal
//should this function take inthe entire grid, the example grid, and (r,c) coords for the top left square??
bool doesGridContainSquare(char[][] grid, char[][] exampleGrid, int startingRow, int startingCol)
{
    bool topLeft = grid[startingRow][startingCol] != exampleGrid[r - startingRow][c - startingCol];
    bool topRight = grid[startingRow][startingCol] != exampleGrid[r - startingRow][c - startingCol];
    bool bottomLeft = grid[startingRow][startingCol] != exampleGrid[r - startingRow][c - startingCol];
    bool bottomRight = grid[startingRow][startingCol] != exampleGrid[r - startingRow][c - startingCol];

    // for(int r = startingRow; r < exampleGrid.Length + startingRow; r++)
    // {
    //     for(int c = startingCol; c < exampleGrid[r - startingRow].Length + startingCol; c++)
    //     {
    //         //check if not equal
    //         //just check the corners
    //         bool topLeft = grid[r][c] != exampleGrid[r - startingRow][c - startingCol];
    //         bool topRight grid[r][c] != exampleGrid[r - startingRow][c - startingCol];
    //         bool bottomLeft;
    //         bool bottomRight;
            
    //         //check if it is a corner

    //         if (grid[r][c] != exampleGrid[r - startingRow][c - startingCol])
    //         {
    //             return false;
    //         }
    //     }
    // }

    return true;
}

//need a function that will generate the Possible square for a NxN array
char[][] createExampleGrid(int N)
{
    
    //can we just loop thru it and create it full of '.'
    //then have 4 lines at the after that set the corners to '#'

    char[][] exampleGrid = new char[N][];

    for (int r = 0; r < N; r++)
    {
        exampleGrid[r] = new char[N];
        Array.Fill(exampleGrid[r], '.');
    }

    //set the corners
    exampleGrid[0][0] = '#';
    exampleGrid[N-1][0] = '#';
    exampleGrid[0][N-1] = '#';
    exampleGrid[N-1][N-1] = '#';

    //print2dArray(exampleGrid);

    return exampleGrid;
}

//print a 2d array
void print2dArray(char[][] grid)
{
    foreach (char[] row in grid)
    {
        Console.WriteLine(new string(row));
    }
}