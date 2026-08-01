a=int(input("Enter a no"))
for i in range(1,11):
    print(a,"*",i,"=",a*i)
l=["Sudee","Nidhi","Shweta"]
for i in l:
    if(i.startswith('S')):
        print(f"Good morning..{i}")
a=int(input("Enter a no"))
i=0
while(i<11):
    print(a,"*",i,"=",a*i)
    i+=1
for i in range(2,a):
    if((a%i)==0):
        print("not prime")
        break
i=0
sum=0
while(i<=a):
    sum+=i
    i+=1
print(sum)
p=1
for i in range(1,a+1):
    p=p*i
print(f"fac {a} is {p}")
'''#n=3lines 
  *
 ***
*****
'''
for i in range(1,a+1):
    print(" "*(a-i),end="")
    print("*"*(2*i-1),end="")
    print("")
'''#n=3lines 
*
***
*****
'''
for i in range(1,a+1):
    print("*"*(2*i-1),end="")
    print("")
'''n=3
* * *
*   *
* * *
*   *
* * *

'''
for i in range (1,a+1):
    if((i%2)==0):
        print("*"," ","*",end="")
    else:
        print("* "*3,end="")
    print("")

'''
* * *
*   *
*   *
* * * '''# circle
for i in range (1,a+1):
    if((i==1) or (i==a)):
        print("*"*a,end="")
    else:
        print("*",end="")
        print(" "*(a-2),end="")
        print("*",end="")
    print("")

for i in range(1,11):
    print(f"{a} * {11-i} =",a*(11-i))
