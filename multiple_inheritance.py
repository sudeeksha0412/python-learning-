# class Employee:
#     company="ABC"
# class Progammer:
#     lang="python"
# class Emp(Employee,Progammer):
#     name="sudee"
#     def fun(self):
#        print(f" {self.name} is working in {self.company} and language ={self.lang}")
# em=Emp()
# em.fun()

#MultiLvel inheritence
class Employee:
    company="ABC"
class Progammer(Employee):
    lang="python"
    def __init__(self):
       print("Inside the programmer")
class Emp(Progammer):
    name="sudee"
    company="xyz" #now only chld compny takes not the parent one
    def __init__(self):
        super().__init__()
        print("Inside the Emp ")
    def fun(self):
       print(f" {self.name} is working in {self.company} and language ={self.lang}")
em=Emp()
em.fun()
