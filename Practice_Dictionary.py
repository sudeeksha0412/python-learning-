# words={
#     "madad":"Help",
#     "Billi":"cat"
# }
# a=input("Enter the word in hind and you wnat its meanig")
# print(f"The meaning in eng {words[a]}")

#---2
# s=set()
# a=input("Enter")
# s.add(int(a))
# a=input("Enter")
# s.add(int(a))
# a=input("Enter")
# s.add(int(a))
# print(s)
#--3
# s=set()
# s.add(18)
# s.add("18")#strig and int
# print(s)
s={}
print(type(s))

#---
s=set()
s.add(20)
s.add(20.0)####-----20===20.0 imppp
s.add("20")
print(s,len(s))

#---6
# d={}
# a=input("Enter fav lang:")
# b=input("Enter your name:")
# d.update({b:a})
# a=input("Enter fav lang:")
# b=input("Enter your name:")
# d.update({b:a})##2nd time u updated 
# a=input("Enter fav lang:")
# b=input("Enter your name:")
# d.update({b:a})
# print(d)
