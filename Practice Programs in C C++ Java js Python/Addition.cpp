#include<stdio.h>
using namespace std;

int Addition(int No1, int No2)
{
    int Result=0;
    Result= No1+No2;
    return Result;
}

int main()
{
    int No1=10,No2=70;
    int Ans=0;
    Ans=Addition(No1,No2);
    printf("Addition is %d", Ans);

}