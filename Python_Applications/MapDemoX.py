CheckEven = lambda No: (No % 2 == 0)

Increament = lambda No :  No + 1

def main():
    Data = [1,2,3,4,5,6]

    print("Input Data : ",Data)

    FData = list(filter(CheckEven, Data))

    print("Data after Filter", FData)

    MData = list(map(Increament, FData))

    print("Data after Map : ",MData)

if __name__ == "__main__":
    main()