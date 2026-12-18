def total(marks):
    return sum(marks)
def percentage(total):
    return total/5
def highest(marks):
    return max(marks)
def lowest(marks):
    return min(marks)
def grade(per):
    if per >= 90:
        return "A+"
    elif per >=80:
        return "A" 
    elif per >=70:
        return "B+"
    elif per >=60:
        return "C+"
    elif per >=50:
        return "D+"
    else:
        return "F"

marks=[]
for i in range(5):
    marks.append(int(input("Enter the marks of subject")))
t=total(marks)
p=percentage(t)

print("Total:",t)
print("Percentage:",p)
print("Highest:",highest(marks))
print("Lowest:",lowest(marks))
print("Grade:",grade(p))
    


def palindrome(n):
    no=n
    rev=0
    while(n>0):
        d=n%10
        rev=rev*10+d
        n=n/10
        if(rev==no):
            return "palindrome:yes"
        else:
            return "palindromer:no"























try:
    var1=int(input("Enter var1"))
    var2=int(input("Enter var2"))
    myvar=var1/var2
    print("result",myvar)
    print("hi...")
except:
    print("can't divide with zero")
print("outside exception")


a=int(input("Enter a"))
b=int(input("Enter b"))
c=a/b
print("a/b= % d"% c)
print("hi i am the program")














# Exercise 1: Write a program that takes a string as input and returns the count of vowels (a, e, i, o, u) in the string.

s=input("Enter a string")
count=0
for ch in s:
    if ch.lower() in "aeiou":
        count=count+1
print("Number of vowels",count)

# Exercise 2: Write a program that takes a list of words as input and returns a new list containing only the words that start with a vowel.

# Exercise 3: Write a program that takes a number as input and returns True if the number is prime, and False otherwise.
n=int(input("Enter a number"))
if n<2:
    print("False")
else:
    prime=True

for i in range (2,n):
        if(n%i==0):
            prime=False
            break
print("prime")
            

    

# Exercise 4: Write a program that takes a list of integers as input and returns the largest and smallest numbers in the list.
n=int(input("Enter the numbers of elements"))
d=[]
for i in range(n):
    s=int(input("Enter the numbers"))
    d.append(s)
largest=max(d)
smallest=min(d)
print("Largest number:",largest)
print("Smallest number:",smallest)
# Exercise 5: Write a program that takes a string as input and returns True if it is a palindrome (reads the same forwards and backwards), and False otherwise.

# Exercise 6: Write a program that takes a list of numbers as input and returns the sum and average of the numbers.
n=int(input("Enter the numbers of elements"))
d=[]
for i in range(n):
    s=int(input("Enter the numbers"))
    d.append(s)
    total=sum(d)
    average=total/len(d)
print("sum=",total)
print("Average=",average)
# Exercise 7: Write a program that takes a string as input and returns the string in reverse order.
s=input("Enter the string")
print(s[::-1])

# Exercise 8: Write a program that takes two lists as input and returns a new list containing the common elements between the two lists.

# Exercise 9: Write a program that takes a list of numbers as input and returns a new list with only the unique elements (removing duplicates).
# Exercise 10: Write a program that takes a sentence as input and returns the words in the sentence in alphabetical order.


























import os
location=os.getcwd()
print("current working directory:",location)
print(location)

import os
files=os.listdir()
print("Files Available;")
for file in files:
    print(file)

import os
os.mkdir("NewFolder")
print("folder created successfully")

import os
print("before changing")
print(os.getcwd())

import os
project="MyProject"
folders=["Image","Videos","Documents"]
os.mkdir(project)
for folder in folders:
    path=os.path.join(project,folder)

