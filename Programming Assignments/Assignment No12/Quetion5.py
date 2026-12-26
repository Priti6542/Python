#write a program which acceptone number and prints that many numbers in reverse order.
#Input: 5
#Output: 5 4 3 2 1

def PrintReverse(No):
    for i in range(No,0,-1):
        print(i)

def main():
    No = int(input("Enter Number: "))
    Ans = PrintReverse(No)
    # print("Reverse numbers are :",Ans)

if __name__ == "__main__":
    main()