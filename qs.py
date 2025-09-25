#find the sum and average of array elements

# Array elements
arr = [10, 20, 30, 40, 50]

# Sum of array elements
total = sum(arr)

# Average of array elements
average = total / len(arr)

print("Sum of array elements:", total)
print("Average of array elements:", average)

#write a program to check whther a file exists before opening it

import os

filename = "test.txt"

if os.path.exists(filename):
    f = open(filename, "r")
    print(f.read())
    f.close()
else:
    print("File does not exist!")

#write a function that accepts a list and returns the sum of its elements

def sum_of_list(numbers):
    total = 0
    for num in numbers:
        total += num
    return total

my_list = [1, 2, 3, 4, 5]
print("Sum:", sum_of_list(my_list))  


