#2.using condition object
import timefrom threading import *

c=condition()
def consumer():
    c.aquire()
    print("consumer waiting")
    time.sleep(3)
    c.wait()
    print("consumer got notification and c")


#1. using event object
# from threading import *
# import time

# from threading import *
# import time

# e = Event()

# def producer():
#     time.sleep(5)
#     print('producer thread producing items...')
#     time.sleep(5)
#     print('producer thread giving notification by setting event')
#     e.set()

# def consumer():
#     print('consumer thread waiting for updation')
#     e.wait()
#     time.sleep(5)
#     print('consumer got notification and consuming items..,')

# t1 = Thread(target=producer)
# t2 = Thread(target=consumer)
# t1.start()
# t2.start()        