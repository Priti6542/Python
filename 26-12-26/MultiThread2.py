##Parallel Processing 

import threading

def Add(A,B):
    Ans = 0
    Ans= A+B
    print("Addition is :", Ans)

def Sub(A,B):
    Ans = 0
    Ans= A-B
    print("Substraction is :",Ans)

def main():
    print("Main Thread Started")

    t1 = threading.Thread(target = Add,args=(11,10,))
    t2 = threading.Thread(target = Sub,args=(11,10,))

    

    
    print("Main Thread Terminated")

if __name__ == "__main__":
    main()