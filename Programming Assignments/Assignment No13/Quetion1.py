# Write a program which accepts length and width of rectange and prints area

def AreaOfRect(No1, No2):
    Area = No1 * No2
    return Area

def main():
    No1 = int(input("Enter Length of rectange: "))
    No2 = int(input("Enter Width of rectange: "))
    Area = AreaOfRect(No1, No2)
    print("Area Of Rectange is :", Area)

if __name__ == "__main__":
    main()