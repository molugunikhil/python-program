#function
def greet_user(name):
    print("hello,",name)
#calling function with arguements
greet_user("hero")
    
#positional arguments
def add(a,b):
    print("sum is:",a+b)
    add(5,10)
    
#default arguements
def greet(name ="guest"):
  print("hello,",name)
greet()
greet("ram")
