# print("hello")

try:
    n1=eval(input("enter n1:"))
    n2=eval(input("enter n2:"))
    n3=n1/n2
    print("n3:",n3)
except:
    print("something went wrong")
finally:
    print("executed finally block")


print("end of the application")        