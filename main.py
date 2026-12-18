from student_module import *
a=input("Enter the name")
b=int(input("Enter the age"))
c=int(input("Enter the mark"))
print("Name=",name(a))
print("Age=",age(b))
print("Mark=",mark(c))
print("Grade=",grade(c))

import file
name=input("Enter the name")
file.displaymsg(name)
file.show() 

from calculator_module import *
a=int(input("Enter the first number"))
b=int(input("Enter the second number"))
print("Sum=",summation(a,b))
print("Mul=",multiplication(a,b))
print("Sub=",subtraction(a,b)) 
print("Div=",division(a,b))

