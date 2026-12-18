dict={"laptop":50000,
      "mobile":25000,
      "fan":30000}
dict1={"mobile":20000,
       "teatre":50000,
       "television":65000}
for key in dict1:
   if key in dict:
      if dict1[key] > dict[key]:
         dict[key] = dict1[key]
   else:
      dict[key]=dict1[key]  
print(dict)


marks=(34,55,60,45,30,45,25)

average=sum(marks)/len(marks)
count=0
for mark in marks:
   if mark > average:
      count=count+1
print("Average",average)
print("students scored above average",count)

numbers=[2,4,5,7,8,11,12]
prime=[]
for n in numbers:
   c=0
   for i in range(1,n+1):
      if n % i==0:
         c = c + 1
   if c == 2:
         prime.append(n)
print(prime)
   