import gc
import time

if __name__ == "__main__":
    gc_old = gc.isenabled()
    gc.disable()




    if gc_old: gc.enable() 
