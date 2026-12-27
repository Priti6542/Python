##Serial wise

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

    Add(10, 11)
    Sub(10, 11)

    print("Main Thread Terminated")

if __name__ == "__main__":
    main()