# Write a program which accepts one number and prints its factors
#Input: 12
#Output: 1 2 3 4 6 12

def Factor(No):
    Result=list()
    for i in range(1, No+1):
        if No % i == 0:
            Result.append(i)
    return Result

            

def main():
    No = int(input("Enter number:"))
    Ans = Factor(No)
    print("Factor of the number is: ",Ans)

if __name__ == "__main__":
    main()