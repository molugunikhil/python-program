#EXAMPLE
fruits = ['apple','banana','mango']
print(fruits)

#adding an element
fruits.append('orange')
print(fruits)

#removing an element from list:
fruits = ['apple','banana','mango','grapes']
fruits.remove('banana') 
print(fruits)

#changing an element:
fruits[1]='grapes'
print(fruits)

#access elements from a list:
fruits = ['apple','banana','mango','grapes','orange']
print(fruits[1])   #first fruit
print(fruits[-1])   #last fruit

#sort the list:
numbers = [5,2,9,1,7]
numbers.sort()
print(numbers)