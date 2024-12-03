import math
with open('input.txt', 'r') as file:
    data = file.readlines()
    
l1 = []
l2 = []

for line in data:
    num1, num2 = line.split()
    l1.append(int(num1))
    l2.append(int(num2))
    
#print("LIST 1: ", l1)
#print("LIST 2: ", l2)


#find distance
TotalDistance = 0

l1.sort()
l2.sort()

for i, val in enumerate(l1):
    dist = abs(l2[i] - val)
    TotalDistance += dist
    
print(TotalDistance)

#part 2

similarity = 0

for i in range(len(l1)):
    count = 0
    val1 = l1[i]
    for j in range(len(l2)):
        val2 = l2[j]
        if val2 > val1:
            break
        elif val2 == val1:
            count += 1
    
    similarity += (val1 * count)
    
print(similarity)
            

for i, val1 in enumerate(l1):
    for j, val2 in enumerate(l2):
        continue