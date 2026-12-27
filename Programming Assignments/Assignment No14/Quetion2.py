# Lmbada function which return cube of that number 

CubeNo = lambda No: No**3
    

def main():
    No = int(input("Enter Number :"))
    Ans = CubeNo(No)
    print("cube of number is :",Ans)


if __name__ == "__main__":
    main()