
import threading

def my_task():
    print("Thread is running")

t = threading.Thread(target=my_task, name="MyThread")

print("Thread Name:", t.name)
print("Thread ID:", t.ident)
print("Is Daemon:", t.daemon)
print("Is Alive:", t.is_alive())

t.start()

print("Is Alive after start:", t.is_alive())

t.join()























"""from threading import *
import time

#4.enumerate

def f1():
    time.sleep(5)
    print("child1 thread name:", current_thread().name)

th1=Thread(target=f1, name="child1") 
th2=Thread(target=f1, name="child2")
th1.start()
th2.start()
print("is child1 alive?",th1.is_alive())
print("is child2 alive?",th2.is_alive())
time.sleep(12)
print("is child1 alive?",th1.is_alive())
print("is child2 alive?",th2.is_alive())
# print("active threads:", enumerate())
for i in enumerate():
    time.sleep(1)
    print(i)"""



#3.active_count


# print("current_thread name:", current_thread().name)
# current_thread().name = "Fortune"
# print("main thread name:", current_thread().name)

# def f1():
#     current_thread().name = "Python"
#     time.sleep(2)
#     print("child1 thread name:", current_thread().name)

# def f2():
#     current_thread().name = "java"
#     time.sleep(2)
#     print("child2 thread name:", current_thread().name)

# th1 = Thread(target=f1, name="python")
# th2 = Thread(target=f2, name="java")
# th1.start()
# th2.start()    
