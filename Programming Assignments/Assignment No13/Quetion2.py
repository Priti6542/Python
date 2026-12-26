# Wrire a program which accepts radius of circle and prints area of circle

def RadiusOfCircle(Radius, PI):
    Area = PI * Radius*Radius
    return Area

def main():
    Radius = int(input("Enter Radius: "))
    Ans = RadiusOfCircle(Radius,PI=3.14)
    print("Area Of Circle: ",Ans)

if __name__ == "__main__":
    main()