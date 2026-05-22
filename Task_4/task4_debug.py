# Corrected Code

numbers = [1, 2, 3, 4, 5]
print(numbers)

print("After iteration:")

for i in numbers[:]:
    numbers.remove(i)

print(numbers)

"""The bug occurs because the list is modified while iterating over it. 
When an element is removed, the indexes of the remaining elements shift left. 
However, the loop continues using the old indexes, which causes some elements to be skipped or may lead to index errors."""

"""The time complexity of this approach is O(n²).

Reason:
- The loop runs O(n) times.
- Each remove() operation takes O(n) time because elements need to shift after removal.

Therefore:
O(n) × O(n) = O(n²)"""