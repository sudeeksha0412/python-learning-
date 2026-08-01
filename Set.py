b=set()#no repetative elements empty set
a={56,2,33,"Sudee",33}#unorderd and alos immutable(not changable )printing if we want order----list
print(a)#only one time 33 wil print
print(a,type(a))
a.add(57)
print(a,type(a))
a.remove(56)
print(a)
c={1,2,3}
b={3,4,5}
print(c.difference(b))#c-b
print(c)#unchanged
c.difference_update(b)
print(c)#chnaged origibal
print(c.union(b))
print(c.intersection(b))
print({1,2}.issubset(c))

# ----prcatice
words={
    "madad":"Help",
    "Billi":"cat"
}
a=input("Enter the word in hind and you wnat its meanig")
print(f"The meaning in eng {words[a]}")
