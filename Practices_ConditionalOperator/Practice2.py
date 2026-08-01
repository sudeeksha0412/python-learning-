a=int(input("ENter sub marks:"))
b=int(input("ENter sub marks:"))
c=int(input("ENter sub marks:"))
tp=(100)*(a+b+c)/300
if(tp>=40 and a>=33 and b>=33 and c>=33):
    print("pass",tp)
else:
    print("fail",tp)