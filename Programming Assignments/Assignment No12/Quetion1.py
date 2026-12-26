# Write a program which accepts one character and checks whether it is vowel or constant

#Input : a
#Output : Vowel

def ChkVowelConsonent(Char):
    if(Char=='a' or Char=='e' or Char=='i' or Char=='o' or Char=='u' or Char=='A' or Char=='E' or Char=='I' or Char=='O' or Char=='U'):
        return True
    else:
        return False


def main():
    Char = (input("Enter a character:"))
    Ans = ChkVowelConsonent(Char)
    if Ans == True:
        print("Character is vowel")
    else:
        print("Character is consonant")



if __name__ == "__main__":
    main()