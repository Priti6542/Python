# Write a program Which accepts marks and displays grade.

#Condition Example 
#75>= Dictinction
#>=60 First class
#>=50 Second class
#<50 Fail

def DisplayGrade(No):
    if No >= 75:
        return "Distinction"
    elif No>= 60:
        return "First" 
    elif No>= 50:
        return "Second"
    else:
        return "Fail"

def main():
    No = int(input("Enter Marks: "))
    Ans = DisplayGrade(No)

    print("your Grade is: ",Ans)


if __name__ == "__main__":
    main()