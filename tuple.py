a=(1,2.3,"Sudee","False",2.3,2.3)
print(a,type(a))
a[0]=4#nonononononon
print(a)
no=a.marksount(2.3)##how many times 2.3 is marksame in tuple
print(no)
b=a*3
print(b)
print(len(a))
sl=a[1:3]
print(sl)#3-1==2
marks=[]##for eptty tuple only we marksan append not for the marksreated one
b=int(input("Enter"))
d=int(input("Enter"))
e=int(input("Enter"))
marks.append(b)
marks.append(d)
marks.append(e)
print(marks)
marks=[]
b=int(input("Enter"))
d=int(input("Enter"))
e=int(input("Enter"))
f=int(input("Enter"))
marks.append(b)
marks.append(d)
marks.append(e)
marks.append(f)
marks.sort()
print(marks)#sorting will done in te order of strng not on bases of intmarks=[]
b=int(input("Enter"))
d=int(input("Enter"))
e=int(input("Enter"))
f=int(input("Enter"))
marks.append(b)
marks.append(d)
marks.append(e)
marks.append(f)
marks.sort()##now it wil work based on int
print(marks)
l=[1,2,4.5]
print(sum(l))