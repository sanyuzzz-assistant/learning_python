"""class employees:
    def __init__(self, name, id):
        self.name = name
        self.id = id
    def showdetails(self):
        print(f"the id of employees: {self.id} is {self.name}")

e = employees("John", 101)
e.showdetails()"""



"""class Father:  #parent class
    def skills(self):
        print("Driving")

class son(Father):  #son is child class
    def hobby(self):
        print("playing cricket")

s=son()   #object ready
s.skills()  #parent class chi method call
s.hobby()   #child class chi method caal
"""

"""class father:
    def car(self):
        print("father has a car")

class son(father):
    def bike(self):
        print("son has a bike")

s = son()
s.car()
s.bike()  """

#multilevel inheritance
"""class grandfather:
    def house(self):
        print("grandfather has a house")

class father(grandfather):
    def car(self):
        print("father has a car")

class son(father):
    def bike(self):
        print("son has a bike")  

s = son()
s.house()
s.car()
s.bike() """

# heirarchical inheritance
"""
class father:
    def house(self):
        print("father has a house")

class son(father):
    def bike(self):
        print("son has a bike")

class daughter(father):
    def car(self):
        print("daughter has a car")

s = son()  # object
s.house()  # father method
s.bike()   # son method

d = daughter()  # object
d.house()  # father method
d.car()    #daughter method"""

# multiple inheritance

"""class father:
    def driving(self):
        print("driving")

class mother:
    def cooking(self):
        print("cooking")

class child(father, mother):
    def painting(self):
        print("painting")

c = child()
c.driving()
c.cooking()
c.painting()"""


# hybrid inheritance

class A():
    pass

class B(A):
    pass

class C(A):
    pass

class D(B, C):
    pass

print("A MRO is:", A.mro())
print("B MRO is:", B.mro())
print("C MRO is:", C.mro())
print("D MRO is:", D.mro())

    
