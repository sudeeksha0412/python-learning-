class Employee:
    company="ABC"
    lang="python"
    @classmethod
    def fun(cls):
       
       print(f" {cls.company} is working on {cls.lang}")#this takes clss attr
    # def fun(self):
       
    #    print(f" {self.company} is working on {self.lang}")
em=Employee()
em.company="xys"#if we giving lik ethis then not the class attribute will be taken the object attr will be taken soo if we want touse clsss attribute only use @classmethod
em.lang="JS"
em.fun()