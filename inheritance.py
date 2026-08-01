class Employee:
    company="ABC"
class Emp(Employee):
    name="sudee"
    def fun(self):
       print(f" {self.name} is working in {self.company}")
em=Emp()
em.fun()