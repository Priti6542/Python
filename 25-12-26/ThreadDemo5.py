
def SumEven(No):
    Sum = 0
    for i in range(2, No, 2):
        Sum=Sum+i
    print("Sum Of Even Elements: ",Sum)

def SumOdd(No):
    Sum = 0
    for i in range(1, No, 2):
        Sum=Sum+i
    print("Sum Of Odd Elements: ",Sum)

def main():
    SumEven(900000000)
    SumOdd(900000000)

   
if __name__ == "__main__":
    main()