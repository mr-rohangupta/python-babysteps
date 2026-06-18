import _thread
import time

def print_name(name, *arg):
    print(name, *arg)


name = 'Rohan Gupta'

_thread.start_new_thread(print_name, (name,1))
_thread.start_new_thread(print_name, (name,1,2,3))

time.sleep(1)