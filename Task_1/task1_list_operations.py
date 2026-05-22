# Take a list of integers as input. 
# Remove duplicates and sort the list.
c = input("Enter numbers:").split()
num = []
for x in c:
    num.append(int(x))
    
print(num)
num.sort(reverse=False)
rem_dupe = set(num)
print(rem_dupe)

#Create a dictionary containing maximum value, minimum value, average value, and frequency of each element.


n = input("Enter numbers:").split()
numb = []
for x in n:
    numb.append(int(x))
    numb.sort(reverse=False)
freq = {}

for x in n : 
    if x in freq:
        freq[x] += 1
    else:
        freq[x] = 1

    
final_result = {
    "max": max(numb) ,
    "min": min(numb),
    "average": sum(numb)/len(numb),
    "frequency": freq
}

print("Maximum:", final_result["max"])
print("Minimum:", final_result["min"])
print("Average:", final_result["average"])
print("Frequency:", final_result["frequency"])


