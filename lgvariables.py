#gloabal variable
x = 100
def func():
#local variable
 y = 50
print("inside function,x=",'x')#access global
print("inside function,y=",'y')#access local
func()
print("outside function,x="'x')#accessible
print('y')