a=[]
for i in range(6):
    b=int(input("Enter the number")) 
    a.append(b)
print(a)
cn=a.count(0)
for i in a:
    if(i==0):
        continue
    print(i,"\t",end="")
print("0\t"*cn)
    

    
    

    


    


    

