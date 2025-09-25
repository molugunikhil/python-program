#create integer array
import array
number = array.array('i',[1,2,3,4,5])
print(number)

#create float array
import array
floats = array.array('f',[1.1,2.2,3.3])
print(floats)

#OPERATIONS ON ARRAYS

#ACCESSING ARRAY
import array
nums = array.array('i',[10,20,30,40])
print(nums[1])
print(nums[2])

#SLICING ARRAY
import array
nums = array.array('i',[10,20,30,40,50])
print(nums[1:4])
print(nums[::-1])

#ADDING ELEMENTS
import array
nums = array.array('i',[1,2,3])
nums.append(4)
print(nums) 

#insert at specific index
nums.insert(1,10)
print(nums)

#removing elements 
nums.remove(10)
print(nums)

#REMOVING ELEMENTS BY INDEX
del nums[0]
print(nums)
