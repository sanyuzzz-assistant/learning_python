
import pickle

student = {
    "name": "Sanyukta",
    "age": 25,
    "course": "Python Full Stack"
}

# Saving data using Pickling
with open("student.dat", "wb") as file:
    pickle.dump(student, file)

print("Student data saved successfully!")

# Retrieving data using Unpickling
with open("student.dat", "rb") as file:
    data = pickle.load(file)

print("Retrieved Student Data:")
print(data)

















"""from threading import *
import time

print(current_thread().name)

#3.without overriding run method
class mythread(Thread):
    def show(self):
        for i in range(5):
            time.sleep(1)
            print("child thread")

mt=mythread()
th1=Thread(target=mt.show)      
th1.start()

for i in range(5):
    time.sleep(1)
    print("main thread")

print("end of an application")"""


#2.creating thread with extending thread class
"""class mythread(Thread):
    def run(self):
        for i in range(5):
            time.sleep(1)
            print("child thread")

            
th1=mythread()
th1.start()

for i in range(5):
    time.sleep(1)
    print("main thread")

print("end of an application")    """



#1.creating thread without class
# def f1():
#     for i in range(5):
#         time.sleep(1)
#         print("child thread")

# th1=Thread(target=f1)   
# th1.start()

# f1()
# for i in range(5):
#     time.sleep(1)
#     print("main thread")       

# print("end of an application")     
