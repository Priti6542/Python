def main():
    Ans = 0
    try:
        print("Enter First Number:")
        No1 = int(input())

        print("Enter Second Number:")
        No2 = int(input())

        Ans = No1/No2

    except ZeroDivisionError:
        print("Uable to devide by 0")

    except ValueError:
        print("Unable to divide With Non integer")

    else:
        print("Divison is :", Ans)

    finally:
        print("Inside Finally Block")

if __name__ == "__main__":
    main()