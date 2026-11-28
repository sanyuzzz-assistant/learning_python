class A:
    def m1(self):
        print("A m1 called1")

class B(A):    
    pass    
    # def m1(self):
    #     print("B m1 called")

class C(A):
    pass
    # def m1(self):
    #     print("C m1 called")

class D(B, C):
    pass
   

d1 = D()
print(D.__mro__)
print(B.mro())
print(A.mro())
# d1.m1()                        