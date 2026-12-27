import multiprocessing 
import os

def SumEven():
    
    print("SumEven Process Started With PID:",os.getpid())
    print("PID of parent OF SumEven is:",os.getppid())
   

def SumOdd():
    
    print("SumOdd Process Started With PID:",os.getpid())
    print("PID of parent OF SumOdd is:",os.getppid())
   

def main():
    print("Main Process Started  With PID :",os.getpid())

    print("PID of Parents Process of Main Process:",os.getpid())


    t1 =multiprocessing.Process(target=SumEven)
    t2 =multiprocessing.Process(target=SumOdd)

    t1.start()   
    t2.start()

    t1.join()
    t2.join()

    print("Main Process Terminated...")

if __name__ == "__main__":
    main()


