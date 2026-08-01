def ab():
    a=input("Enter name:")
    b=input("Enter age:")
    print(f"Hi {a} your age is {b}")
ab()
ab()
def avg(a,b):
    avera=(a+b)/2
    print(f"Avg {avera}")
avg(2,2)
def joke(a,b):
    print(f"HI,{a} Bye {b}")
    return "TATA"

blah=joke("Sudee","BYE")
print(blah)

def hy(a,b="Bye"):##DEfault value to b
    print("Good day "+a)
    print(b)
hy("Sudee","tata")    
hy("Sudee")

'''
---recursion'''

def fact(n):
    if(n==1 or n==0):
        return 1
    else:
        return n * fact(n-1)

n=int(input("Enter a no"))
print(f" the fact of no {n} is {fact(n)}")

n=input("ENter the no")

