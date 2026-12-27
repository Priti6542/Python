#using map written Square of each number 

Square = lambda Data: Data**2
        
def main():
    Data = [10,20,30,40]

    print("Input Data:",Data)

    MData = list(map(Square, Data))
    print(MData)

if __name__ == "__main__":
    main()
