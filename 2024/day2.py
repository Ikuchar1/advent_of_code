list_of_lists = []

with open("day2.txt", "r") as file:
    for line in file:
        numbers = list(map(int, line.split()))
        list_of_lists.append(numbers)

def is_safe(arr):
    """Check if a report is safe under the original rules."""
    if len(arr) <= 1:
        return True  # Single-element or empty lists are safe by default
    
    hasIncreased = arr[1] >= arr[0]
    for i, currVal in enumerate(arr[:-1]):
        nextVal = arr[i + 1]

        # Check for consistent direction
        if (nextVal >= currVal) != hasIncreased:
            return False

        # Check for magnitude of change
        change = abs(nextVal - currVal)
        if change > 3 or change < 1:
            return False
    
    return True

def safe_with_dampener(arr):
    if is_safe(arr):
        return True
    
    for i in range(len(arr)):
        modified_arr = arr[:i] + arr[i + 1:]
        if is_safe(modified_arr):
            return True
        
    return False

count = 0
for arr in list_of_lists:
    if safe_with_dampener(arr):
        count += 1
        
print(count)