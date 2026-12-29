

import sys

def main():
    if (len(sys.argv )== 1):
        print("Unable to Procced")
        print("Use --h for getting help")
        print("use --u for getting the usage of automation scrpt")
        return

    if(len(sys.argv) !=3):
        print("Invalid no of Arguments")
        return 
    
    No1 = int(sys.argv[1])

    No2 = int(sys.argv[2])

    Ans = No1/No2
    print("Divison is :", Ans)


if __name__ == "__main__":
    main()