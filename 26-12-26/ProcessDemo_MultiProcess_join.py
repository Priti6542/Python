import time
import multiprocessing

def SumEven(No):
    Sum = 0
    print("SumEven thread Started")
    for i in range(2, No, 2):
        Sum=Sum+i
    print("Sum Of Even Elements: ",Sum)

def SumOdd(No):
    Sum = 0
    print("SumOdd Thread Started")
    for i in range(1, No, 2):
        Sum=Sum+i
    print("Sum Of Odd Elements: ",Sum)

def main():
    print("Main thread Started")
    start_time = time.perf_counter()

    t1 = multiprocessing.Process(target=SumEven,args=(90000000,))
    t2 = multiprocessing.Process(target=SumOdd,args=(9000000,))

    t1.start()
    t2.start()

    t1.join()       #wait krnar thread one comple honyachi 
    t2.join()       #ani he swcons thread complete honyachi

    end_time = time.perf_counter()

    print(f"Time required: {end_time - start_time:.4f}")

    print("Main thread Terminated...")

if __name__ == "__main__":
    main()