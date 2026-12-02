#1.without multi threading:

from threading import Thread
import time
def doubles(numbers):
    for n in numbers:
        time.sleep(1)
        print("double is:", 2*n)

def squares(numbers):
    for n in numbers:
        time.sleep(1)
        print("square is:", n*n)

numbers=[2,3,4,5,6]
th1=Thread(target=doubles,args=(numbers,))        
th2=Thread(target=squares,args=(numbers,))
th1.start()
th2.start()