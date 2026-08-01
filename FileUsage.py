f=open("text.txt","r")
data=f.read()
print(data)
d="Hi sudee"
f=open("text.txt","w")
f.write(d)
f.close()
f=open("text.txt")
lines=f.readline()
print(lines,type(lines))
# one method one more at down
line1=f.readline()
print(line1,type(line1))
line2=f.readline()
print(line2,type(line2))
line3=f.readline()
print(line3,type(line3))
line4=f.readline()
print(line4,type(line4))
line5=f.readline()
print(line5=="")##thereis no 5th line 
line=f.readline()
while(line!=""):
    print(line,type(line))
    line=f.readline()

f.close

d="Amazing sudee"
f=open("text.txt","a")  
f.close()
d="Amazing wow yar"
f=open("text.txt","w+")   #update over write w+ 
f.write(d)
f.close()


f=open("text.txt")
print(f.read())
f.close
'''same can with sts explicity close is not required'''
with open("text.txt") as f:
    print(f.read())
