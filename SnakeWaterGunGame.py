import random
computer=random.choice([1,0,-1])
youChoice=input("Enter your choice")
yourDic={"s":1,"w":-1,"g":0}
ReverDic={1:"Snake",-1:"Water",0:"Gun"}
you=yourDic[youChoice]
print(f"You choose {ReverDic[you]} and \n Computer choose {ReverDic[computer]}")
if(computer==you):
    print("Match draw")
else:
    if(computer==1 and you==0):
        print("You Win ")
    elif(computer==1 and you==-1):
        print("You Lost ")
    elif(computer==0 and you==1):
        print("You Lost ")
    elif(computer==0 and you==-1):
        print("You Win ")
    elif(computer==-1 and you==0):
        print("You Lost")
    elif(computer==-1 and you==1):
        print("You Win ")
    else:
        print("Smthg went wrong")    