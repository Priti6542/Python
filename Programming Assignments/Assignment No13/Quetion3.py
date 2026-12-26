#Write program which accept one number and checks wheather it is perfect number or not
# Input: 6
#Output: Perfect Numbar 

def PerfectNum(No):
    Sum = 0
    for i in range (1,No):
        if No%i == 0:
            Sum =Sum + i
            
    return Sum == No


def main():
    No = int(input("Enter Number :"))
    Ans = PerfectNum(No)

    if Ans == True:
        print(No,"is perfect Number ")
    else:
        print(No, "is not perfect number")
    


if __name__ == "__main__":
    main()
