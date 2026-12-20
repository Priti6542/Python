import MarvellousList       #import from MarvellousList file 

def main():
    Data = []

    Size = int(input("Enter Number Of Elements : "))

    print("Please Enter the Elements : ")
    for i in range(Size):
        No = int(input())
        Data.append(No)

    Answer = MarvellousList.Summation(Data)
    print("Summation is : ",Answer)

    
if __name__ == "__main__":
    main()