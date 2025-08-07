num=int(input("enter a number"))
flag= false

if num==1:
    print(f"{num},is not a prime number")
elif num>1:
    for i in range (2,num):
         if (num%1)==0:
             flag=True
             break
if flag:
    print(f"{num},is not a prime number")
else:
     print(f"{num},is a prime number")

lower=1
upper=10

print("prime numbers between",lower,"and",upper,"are:")
for num in range(lower,upper+1):
  if num>1:
     for i in range(2,num):
        if(num%1)==0:
            break
       else:
             print(num)
