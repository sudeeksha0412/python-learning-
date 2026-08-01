# ----1 
f=open("poem.txt","r")
data=f.read()
if("twinkle" in data):
    print(f"Contains twinkle word and the poem .txt conatsins  {data}")
else:
    print("No words like twinkle")
f.close()

# -----2
n=int(input("Enter the score:"))
def game(n):
    with open("High_Score.txt")as f:
        data=f.read()
        print(f"Th score previos {data}")
        if(data!=""):
            data=int(data)
        else:
            data=0
    if(n>data):
        with open("High_Score.txt","w")as f:
            f.write(str(n))
            print(f"The Score now{n}")
game(n)
print("Finished ")

# ---3
age=int(input("Enter your age:"))
def tablegenerate(i):
    table=""
    for j in range(1,11):
        with open(f"tables/table_{i}.txt","w+")as f:
            table+=f"{i}*{j}={i*j}\n"
            f.write(table)
for i in range(2,21):
    tablegenerate(i)


# ----4
with open("DonkeyFile.txt","r") as f:
    data=f.read()
    print(f"Data in donkey file:{data}")
    if("Donkey" in data):
        with open("DonkeyFile.txt","w+") as f:
            updated=data.replace("Donkey","#####")
            f.write(updated)
with open("DonkeyFile.txt","r") as f:
    dataUp=f.read()
    print(f"Now Data in donkey file:{dataUp}")

with open("text.txt","w") as f:# clrs evryext in text.txt wipe out
    f.write("")
        


