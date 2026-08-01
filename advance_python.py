from functools import reduce

#Walrus
# if(n:=len([1,2,3,4]))>3:
#     print(f"the list is length of {n} greater than 3")
# a :int=1# thi telss all gives integer methods
# # def func(a :int ,b :int)->int:
#     #a and b is int and function returns integer

# #simillar to switch-->match
# def fun2(status):

#     match(status):
#         case 200:
#             return "hi"
#         case 400:
#             return "helloo"
#         case _:
#             return "None"
# print(fun2(200))

# try:
#     a=int(input("Enter a value"))
#     val=a/0
# except Exception as e:
#     print(e)

# else:

#     print("Inside else")#f try is succesffull executed then else will also executed
# finally:
#     print("This is mandatory to print")
# #crtng or rasiing an custom excpetion 
#     a=int(input("Enter a value"))
#     b=int(input("Enter a value"))
#     if(b==0):
#         raise ZeroDivisionError("hey our program is not meant to devide no by zero")
#     print(a/b)

# __main__

def Func3():
    print("Inside the Fuction3 ")
    # print(__name__)#__main__ -->this is file runned directly isnide present
if __name__=="__main__":
    Func3()



####

a=[1,2,3]
sqaured=[]
for i in a:
    sqaured.append(i*i)
print(sqaured)#like this we can do i an other way belowww

squared2=[i*i for i in a]#easy way
print(squared2)

#lambda
#lambda argumnets:expression
square=lambda a:a*a
print(square(4))# thi is 4*4
sum2=lambda a,b,c:a+b-c
print(sum2(5,5,2))

#join

l=["apple","orange"]
#string
result="  and  ".join(l)
print(result)

a="{1} is good {0}".format("sudee","girl")
print(a)

# map func
l2=[1,2,3]
squre=lambda a:a*a
slist=map(square,l2)
print(list(slist))

#filter

def even(n):
    if(n%2==0):
        return True
    return False
res=filter(even,l2)
print(list(res))

#Reduce

sum=lambda a,b:a+b
re2=reduce(sum,l2)
print(re2)