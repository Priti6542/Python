import multiprocessing
import os

def SumEven():
    print("SumEven Process Startd With PID: ", os.getpid())
    print("PID of parent of SumEven is :",os.getppid() )
   
def SumOdd(): 
    print("SumOdd Process Startd With PID: ", os.getpid())
    print("PID of parent of SumOdd is :",os.getppid() )

def main():
    print("Main Process Started With PID: ",os.getpid())
    print("PID of paraent process of main process: ",os.getppid())

    t1 = multiprocessing.Process(target=SumEven)
    t2 = multiprocessing.Process(target=SumOdd)

    t1.start()
    t2.start()

    t1.join()       #wait krnar thread one comple honyachi 
    t2.join()       #ani he swcons thread complete honyachi

    print("Main Process Terminated...")

if __name__ == "__main__":
    main()