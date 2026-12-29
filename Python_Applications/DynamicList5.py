def Summation(Values):
    Sum = 0
    for x in Values:
        Sum = Sum + x
    
    return Sum

def main():
    Data = []

    Size = int(input("Enter Number Of Elements : "))

    print("Please Enter the Elements : ")
    for i in range(Size):
        No = int(input())
        Data.append(No)

    Answer = Summation(Data)
    print("Summation is : ",Answer)

    
if __name__ == "__main__":
    main()