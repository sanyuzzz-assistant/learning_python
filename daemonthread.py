
import threading
import time

def background_task():
    while True:
        print("Background task is running...")
        time.sleep(1)

t = threading.Thread(target=background_task)
t.daemon = True

t.start()

print("Main program is running")
time.sleep(3)

print("Main program finished")















"""from threading import *
import time
print("Is current thread daemon:", current_thread().daemon)
def f1():
    time.sleep(1)
    print("child thread")

th1=Thread(target=f1)
print("is child thread daemon:",th1.daemon)
th1.daemon=True
print("is child thread daemon:",th1.daemon)
th1.start()    """