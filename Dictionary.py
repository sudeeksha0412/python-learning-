a={
     "sudee":"bold",
     "YEA":"NO",
      list:[1,2,3],
      tuple:("Sudd",11,1.2),
      0:"harry"
}
b={}
print(b.items())
print(len(a))
print(a.keys())
print(a.values())
a.update({"sudee":"fine","nidhi":"08"})
print(a["sudee"])
print(a.get("YEA1"))
print(a["YEA1"])
print(a.items())
b=a.copy()
# print(b)
b.clear()
print(b)
b=dict.fromkeys(a,0)
print(b)

