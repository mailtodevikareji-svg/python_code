


thisdict={
    "brand":"ford",
    "model":"mustang",
    "year":1964
}
thisdict.update({"year":2000})
print(thisdict)

thisdict={
    "brand":"ford",
    "model":"mustang",
    "year":1964
}
thisdict.pop("model")















myset={"monday","sunday"}
print(myset)
print(type(myset))
myset=set(["tuesday","friday"])
print(myset)
print(type(myset))
 
days=set(["sunday","monday","tuesday"])
print(days)
days.add("wednesday")
days.add("thursday")
print(days)
for i in days:
    print(i)
print(type(days))

months=set(["january","february","march","april"])
print(months)
months.discard("january")
months.discard("march")
print(months)
months.remove("april")
print(months)

days1={"monday","tuesday","wednesday"}
days2={"thursday","friday","monday"}
print(days1-days2)

months1={"march","april","may"}
months2={"may"}
print(months1&months2)














num=[10,15,20,25,30,35]
even=0
odd=0
for i in num:
    if(i%2==0):
        even+=1
    else:
        odd+=1
print("even number",even)
print("odd number",odd)

num=[5,10,15,20,25]
total=0
for i in num:
    total+=i
print("sum=",total)

marks=[80,75,90,85,70]
total=0
for i in marks:
    total+=i
    avg=(total//len(marks))
print("average",avg)

num=[-5,10,-8,15,20,-3]
positive=0
negative=0
for i in num:
    if(i<0):
        negative +=1
    else:
        positive +=1
print("positive number",positive)
print("negative",negative)

num=[25,60,45,80,30,90]
for i in num:
    if(i>50):
        print(i)

        


























mylist=[1,2,3,4,5,6,7]
print(mylist[0])
print(mylist[1])
print(mylist[2])
print(mylist[3])
print(mylist[0:6])
print(mylist[:])
print(mylist[2:5])
print(mylist[1:6:2])
mylist=[1,2,3,4,5]
print(mylist[-1])
print(mylist[-3:])
print(mylist[:-1])
print(mylist[-3:-1])
mylist=["apple","banana","orange"]
print(mylist[1])
mylist=["apple","banana","orange"]
if"apple" in mylist:
    print("yes,'apple' is in the fruits list")
mylist=["apple","orange","banana"]
mylist[2]="grapes"
print(mylist)
mylist=["apple","banana","cherry","grapes","jeery"]
mylist[1:3]=["blackcurrant","watermelon"]
print(mylist)
mylist=["apple","banana","cherry"]
mylist[1:3]=["watermelon"]
print(mylist)
mylist=["apple","banana","cherry"]
mylist.insert(2,"waterlemon")
print(mylist)
mylist=["apple","banana","cherry"]
mylist.append("orange")
print(mylist)
mylist=["apple","banana","cherry"]
mylist.clear()
print(mylist)
mylist=["apple","banana","cherry"]
mylist.pop(1)
print(mylist)









9






















mylist1=["john",102,"USA"]
mylist2=[1,2,3,4,5,6]
print(mylist1)
print(mylist2)
print(type(mylist1))
print(type(mylist2)) 
















myvar="hello, and welcome to my world."
myvar=myvar.capitalize()
print(myvar)

myvar="I love apples,apple are my favourite fruit"
cnt=myvar.count("apple")
print(cnt)

txt="Hello,welcome to my world."
out=txt.startswith("Hello")
print(myvar)

myvar="Hello,welcome to my world."
oct=myvar.endswith(".")
print(oct)

txt="Hello,welcome to my world"
myvar=txt.find("welcome")
print(myvar)


txt="company12"
myvar=txt.isalpha()
print(myvar)


txt="companyx"
myvar=txt.title()
print(myvar)

txt="welcome to python"
myvar=txt.title()
print(myvar)

txt="welcome to python"
myvar=txt.upper()
print(myvar)


txt="WELCOME TO PYTHON"
myvar=txt.lower()
print(myvar)

txt="5000"
myvar=txt.isdigit()
print(myvar)

txt=" "
myvar=txt.isspace()
print(myvar)

txt="Hello,And Welcome To My World!"
myvar=txt.istitle()
print(myvar)

txt="hello world!"
myvar=txt.islower()
print(myvar)

txt="HELLO WORLD"
myvar=txt.isupper()
print(myvar)







print("Hello\rWorld")
print("Hellowo\rld")
print("Hello\nWorld")
print("This is a program: \\ ")
print("c:\newfolder\test")
print("C:\\newfolder\\test")
print("Hello\b")
print(r"c:\newfolder\test")
print("This \
is \
a \
trick")




myvar1=3
myvar2=6
print(myvar1,myvar2)
print('value of myvar1:',myvar1,'and myvar2:',myvar2)
print('value of myvar1:'+ str(myvar1)+'and myvar2:'+str(myvar2))
print('value of myvar1:%d and myvar2:%d'% (myvar1,myvar2))
print('value of myvatr1:{}and myvar2:{}'.format(myvar1,myvar2))
print(f'value of myvar1:{myvar1} and myvbar2:{myvar2}')
mystr="python"
del mystr
print(mystr)









mystr1='Hello python'
print(mystr1)
mystr2="Hello python"
print(mystr2)






a=int(input("enter the number"))
reverse=0
while(a>0):
    digit=a%10
    reverse=reverse*10+digit
    a=a//10
print("reversed number=",reverse)





i=0
while i<10:
    print(i)
    i=i+1
i=0
while i<10:
    if(i==7):
        break
    else:
        print(i)
        i=i+1
else:
    print("not here")
    print("here")

 



for i in range(1,21):
    if(i==3):
        continue
    if(i==18):
        break
    print(i)


a=int(input("Enter the number"))
b=int(input("enter the stop number"))
for i in range(a,b,-1):
    print(i)
for i in range(20,1,-2):
    print(i)



for i in range(11):
    print(i,end = ' ')
print(i)    
  
for i in range(5):
    print("Deksha")
    print()

for i in range(2,21,2):
    print(i,end = ' ')

for i in range(1,10,2): 
     print(i,end = ' ')
for i in range(5,21,5):
    print(i)


