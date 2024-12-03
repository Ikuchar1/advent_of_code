with open("day3input.txt", "r") as file:
    content = file.read()
                                      
import re


# Regular expression to find valid `mul(X,Y)` instructions
mul_pattern = r"mul\((\d+),(\d+)\)"
control_pattern = r"do\(\)|don't\(\)"


# Find all matches
mul_matches = [(match.start(), match.groups()) for match in re.finditer(mul_pattern, content)]
control_matches = [(match.start(), match.group()) for match in re.finditer(control_pattern, content)]

all_matches = sorted(mul_matches + control_matches, key = lambda x: x[0])

enabled = True
sum = 0

for position, match in all_matches:
    if isinstance(match, tuple):
        if enabled:
            x, y = map(int, match)
            sum += x * y
    else :
        if match == "do()":
            enabled = True
        elif match == "don't()":
            enabled = False

# Calculate the sum of all valid multiplication results

print(sum)    