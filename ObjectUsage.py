class Employee:
    name="sudee"# class attribute
    age=19
    def call(self):
        print(f"The name is {self.name} and age {self.age}")
    def simple(self):
        print("Hello....")
    def __init__(self):
        print("I am creating an object")
    # def __init__(self,name,age,place):
    #     self.name=name
    #     self.age=age
    #     self.place=place
    #     print(f"I am creating an object{name},{age},{place}")
    @staticmethod
    def simple1():
        print("GMMMM....")
    
s=Employee()
# s=Employee("Nidhi",19,"Ujire")
# s.place="Karinja"# instance attribute
# s.name="SUDEEKSHA"
# print(s.name,s.age,s.place)
s.call()#Employee.call(s)
s.simple()#Employee.simple(s)
s.simple1()#Employee.simple(s)