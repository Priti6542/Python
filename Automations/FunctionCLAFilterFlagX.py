

import sys

def main():
    if (len(sys.argv )== 1):
        print("Unable to Procced")
        print("Use --h for getting help")
        print("use --u for getting the usage of automation scrpt")
        return

    if(len(sys.argv)==2):
        if(sys.argv[1] == "--h" or sys.argv[1] == "--H"):
            print("For Divison enter two numbers seprated by space")
            print(f"Example : python {sys.argv[0]} 21 7")
            return
        
        elif(sys.argv[1]== "--u" or sys.argv[1]== "--U"):
            print(f"Usage : python {sys.argv[0]} 21 7")
            print("First Argument : Any Integer")
            print("Second Argument : Any Integer")
            return

        else:
            print("Invalid Flag: use either --h or --u")
            return

    if(len(sys.argv) !=3):
        print("Invalid no of Arguments")
        return 

    print("-"*41)
    print("------Marvellous Automation System------")
    print("-"*41)

    No1 = int(sys.argv[1])

    No2 = int(sys.argv[2])

    Ans = No1/No2
    print("Divison is :", Ans)

    print("-"*41)
    print("----------------Thank You----------------")
    print("-"*41)
    


if __name__ == "__main__":
    main()