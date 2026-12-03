
import threading

balance = 0
lock = threading.Lock()

def update_balance():
    global balance

    for i in range(100000):
        with lock:
            balance += 1

t1 = threading.Thread(target=update_balance)
t2 = threading.Thread(target=update_balance)

t1.start()
t2.start()

t1.join()
t2.join()

print("Final Balance:", balance)




















"""from threading import *
import time

#3.using semaphore
l=Semaphore

def display(name):
    l.acquire()
    for i in range(3):
        print("good morning:",end="")
        time.sleep(1)
        print(name)
    l.release()

th1=Thread(target=display)"""    


#using rlock

# l=Lock()

# def factorial(x):
#     l.acquire()
#     if x==1 or x==0:
#         f=1
#     else:
#         f=x*factorial(x-1)
#     l.release()
#     return f

# def result(n):
#     print("the factorial of",n,"is",factorial(n))    

# th1=Thread(target=result,args=(4,))
# th2=Thread(target=result,args=(6,))
# th1.start()
# th2.start()