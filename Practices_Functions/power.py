n=int(input("Enter the no:"))
p=int(input("Enter the power:"))
print(f"number:{n}")
print(f"power:{p}")
def power(n,p):
    out=n
    for j in range(1,p):
        out*=n
    print(out)
data=power(n,p)


