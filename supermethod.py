
      #person is parent class in that __init__() is a constructor
class person():
    def __init__(self, name, age, cls):
        self.name = name    #self.name the name is stored
        self.age = age
        self.cls = cls

class student(person):
    def __init__(self, name, age, cls, roll, marks):
        super().__init__(name, age, cls)
        self.roll = roll
        self.marks = marks

    def display(self):
        print("student name is:", self.name)
        print("student age is:", self.age)
        print("student cls is:", self.cls)
        print("student num is:", self.roll)
        print("student marks are:", self.marks)

s = student("Anand", 30, "Python", 123, 99.5)
s.display()        #prints all values

"""If the Person class has 10 variables and the Student
class needs all of them, there is 
no need to create those 10 variables again in the Student class. 
super().__init__(...)"""


class parent():
    a=10

    def __init__(self):
        self.b = 20

    def m1(self):
        print("parent class method")

    @classmethod
    def m2(cls):  
        print("parent class Class method")

    @staticmethod
    def m3():
        print("parent class static method")

class child(parent):
    a = 88

    def __init__(self):
        self.b = 30

        super().__init__()

        print(super().a)  #a access from parent class
        print(self.b)


        super().m1()
        super().m2()
        super().m3()                

c = child()
print(c.a)        