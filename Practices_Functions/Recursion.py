a=int(input("Eter a no"))
b=int(input("Eter a no"))
c=int(input("Eter a no"))
def fun(a,b,c):
    if(a>b and a>c):
        return f"{a} is greater"
    elif(b>a and b>c):
        return f"{b} is greater"
    else:
        return f"{c} is greater"
print(f"Great {fun(a,b,c)}")
n=int(input("Enter a no:"))
def sumrecur(n):
    if(n==1):
        return 1
    return sumrecur(n-1)+n
print(f"Sum: {sumrecur(n)}")
'''
***
**
*

'''
n=int(input("Enter the no"))
def star(n):
    if(n==0):
        return
    print("*"*n)
    star(n-1)
print(f"Here we go {star(n)}")
# c-f c/5=(f-32)/9
# inch to cm   inch*2.54
l=["Sudee","Nidhi","niree","ee"]
def fun(l,word):
    for i in l:
        if(i==word):
            l.remove(word)
    return l
# print(fun(l,"ee"))
l=["Sudee","Nidhi","niree","ee"]
def fun(l,word):
    n=[]
    for i in l:
        if(not(i==word)):
            n.append(i.strip(word))
        
    return n
print(fun(l,"ee"))
print(f"Multipication of 5 ")
def mul(n):
    for i in range(1,11):
        print(n,"*",i,"=",n*i) 
mul(5) 









