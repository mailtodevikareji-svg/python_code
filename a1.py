s=input("Enter the string")
print(s[::-1])


# Task 1: Student Information

# Create a file student.txt and store a student's Name, Age, Course, and Phone Number. Display the stored details.
f1=open("student.txt","r")
print(f1.read())
f1.close()
# ---
# Task 2: Word, Line, and Character Counter


# Read a text file and display:

# Total number of lines
# Total number of words
# Total number of characters
f1=open("model.txt","r")
content=f1.readlines()
n=len(content)
print(n)
f1.close()

f1=open("model.txt","r")
data=f1.read()
words=len(data.split())
characters=len(data)
print("total number of words:",words)
print("total no of characters:",characters)
f1.close()

# ---
# Task 3: Search a Word

# Accept a word from the user and check whether it exists in a file. Also display how many times it appears.
n=input("Enter a word")
f1=open("student.txt","r")
s=f1.read()
p=s.lower()
print(p)
l=p.count(n)
print(l)


# ---



#create a function that check whether a customer  can withdraw a requested amount based on available accnt balance and minimum balance requirement
f1=open("f1.txt","r")
print(f1.read())

f1=open("f1.txt","rb")
print(f1.read())

f1=open("f1.txt","r+")
print(f1.read())

f1=open("f1.txt","rb")
print(f1.read())
f1.close()

f1=open("f1.txt","r+")
print(f1.read())
f1.write("\nwelcome")
f1.close()

f1=open("f1.txt","w+")
f1.write("python")
f1.seek(0)
print(f1.read())
f1.close()

f1=open("f1.txt","wb+")
f1.write(b"eliii")
f1.seek(0)
print(f1.read())
f1.close()

f1=open("f1.txt","a")
f1.write("\nwelcome")
f1.close()

f1=open("f1.txt","ab")
f1.write(b"\npython")
f1.close()

f1=open("f1.txt","a+")
f1.write("\nWelcome")
f1.seek(0)
print(f1.read())
f1.close()

















def withdraw(balance,amount,minimum_balance):
   if balance-amount>=minimum_balance:
      print("withdrawal successfull")
      print("Remaining balance",balance-amount)
   else:
      print("withdrawal denied")
      print("insufficient balance")


withdraw(1000,1000,2000)


#create a fn that calculates the total ticket cost based on the number of tickets,ticket type(adult/child)and applicable discount


     


# def balance()

# b = int(input("Enter balance : "))
# a = int(input("Enter amount : "))

# print(balance(b,a))
 





# import re
# txt="The rain in spain"
# x=re.findall("ai",txt)
# print(x)

# import re
# txt="The rain in spain"
# x=re.search("\s",txt)
# print("The first white space character is located in position:",x.start())

# import re
# txt="The rain in spain"
# x=re.split("\s",txt)
# print(x)

# import re
# txt="The rain in spain"
# x=re.sub("\s",",",txt)
# print(x)

# import re
# txt="hello planet"
# x=re.findall("^hello planet",txt)
# if x:
#    print("yes,the string starts with 'hello'")
# else:
#    print("No match ")

# import re
# txt="The rain in spain"
# x=re.findall("[arn]",txt)
# print(x)

# import re
# txt="the rain in spain"
# x=re.findall("[a-n]",txt)
# print(x)

# import re
# txt="the rain in spain"
# x=re.findall("[^arn]",txt)
# print(x)

# import re
# txt="The rain in spain"
# x=re.findall("[0123]",txt)
# print(x)

# import re
# txt="The rain in spain"
# x=re.findall("[0-5][0-9]",txt)
# print(x)






# marks=(34,55,60,45,30,45,25)

# average=sum(marks)/len(marks)
# count=0
# for mark in marks:
#    if marks > average:
#       count=count+1
# print("Average",average)
# print("students scored above average",count)
   

# a=[]
# p=[]
# n=int(input("Enter the number of elements"))
# n.append(a)

   




   




















# n=int(input("Enter the numbers of elements :"))
# lst=[]
# for i in range(n):
#    lst.append(int(input()))
# unique = []
# for i in lst:
#    if i not in unique:
#       unique.append(i)
# print("unique list")
# print(unique)

# n=int(input("Enter the numbers of elements"))
# lst=[]
# for i in range(n):
#    lst.append(int(input()))
#    unique = []
#    for i in lst:
#       if i not in unique:
#          unique.append(i)
# largest=max(unique)
# print("second largest element")
# print(max(unique))

# text=input("Enter a string ")
# for ch in text:
#    if ch!="":
#       print(ch  )














# numbers=[]
# for i in range(10):
#    a=int(input("Enter the numbers"))
#    numbers.append(a)
# print("list",numbers)
# print("maximum",max(numbers))















# var=10
# var+1
# print(var)






# x=lambda a,b:a+b
# print(x(5,4))

# x=lambda a:a*a
# print(x(10))


# x=lambda a:"even" if a%2==0 else "odd"
# print(x(10))

# numbers=[]
# for i in range(10):
#    a=int(input("Enter the numbers"))
#    numbers.append(a)
# print("list",numbers)
# print("total",sum(numbers))
# print("maximum",max(numbers))
# print("minimum",min(numbers))
# print("average",sum(numbers)//len(numbers))
# print("ascending order",)


# text = input("Enter a string: ")

# print("Length:", len(text))
# print("List of Characters:", list(text))
# print("Reversed String:", text[::-1])
# print("Data Type:", type(text))



# numbers = [10, 20, 30, 10, 40, 20, 50, 30]

# unique = list(set(numbers))
# unique.sort()

# print("List after removing duplicates:", unique)
# print("Largest Number:", max(unique))
# print("Smallest Number:", min(unique))



   
















# num=int(input("Enter  the number between 1 and 100"))
# if(num%3==0 and num%5==0): 
#    print("FizzBuzz")
# elif(num%3==0):
#    print("Fizz")
# elif(num%5==0):
#    print("Bizz")
# else:
#    print("not divisible by 3 and 5")

# text=input ("Enter a string")
# for ch in text:
#    print(ch)

# count=0
# for i in range(100,201):
#    if(i%3==0 and i%5==0):
#       count=count+1
# print("count=",count)

# var1=[5,4,1,3,2]
# var2=[6,8,4,7,5]
# result=[]      
# for i in var1:
#  if i not in var2:
#     result.append(i)
# for i in var2:
#    if i not in var1:
#       result.append(i)

# result.sort()
# print(result)
 
# var=(4,3,2,1,7,6,8,5,9)
# maximum=max(var)
# minimum=min(var)
# result=maximum-minimum
# print("maximum=",max)
# print("minimum=",min)
# print("Difference=",result)

# var=['yes','no','yes','yes','no','yes']
# l




   











# def add(a,b):
#    print(a+b)
# add(4,5)

# def func(name,city):
#    print(name,city)
# func(name="sreejith",city="pattambi")

# def printme(salary,bonus=1000):
#    print(f"salary is {salary} and bonus is{bonus}")
# printme(salary=5000)


# def stress(*numbers):
#    sum=0
#    for i in numbers:
#         sum=sum+i
# print(stress(15,20,10))



# def calculate(a,b):
#    return a+b,a*b
# sum,diff=calculate(2,5)
# print(sum,diff)
   




# def hello():
#    print("hello world")
# hello()


# def greet():
#     print("welcome to python program")
# greet()

# def student_details(name,course):
#     print(name)
#     print(course)
# student_details("keerthi","bba")

# def add(a,b):
#     print(a+b)
# add(4,5)

# def square(a):
#     print(a*a)
# square(2)
    
# def even_numbers():
#     for i in range(1,11):
#      if(i%2==0):
#         print(i)
# even_numbers()

