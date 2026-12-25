def Table(No):
    Result = list()

    for i in range(1, 11):
        Result.append(No * i)

    return Result


def main():
    No = int(input("Enter a number: "))

    Result = Table(No)

    for i in range(1, 11):
        print(No, "*", i, "=", Result[i-1])


if __name__ == "__main__":
    main()