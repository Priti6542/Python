from functools import reduce

CheckEven =lambda No: (No % 2 == 0)

Increament = lambda No: No + 1

Addition =lambda A,B: A + B

def main():
    Data = [1,2,3,4,5,6]

    print("Input Data : ",Data)

    FData = list(filter(CheckEven, Data))

    print("Data after Filter", FData)

    MData = list(map(Increament, FData))

    print("Data after Map : ",MData)

    RData= reduce(Addition, MData)

    print("Data after reduce :", RData)

if __name__ == "__main__":
    main()