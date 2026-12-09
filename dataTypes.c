#include <stdio.h>

int main(){
    char myGrade = 'A';
    float myNum = 5.75;



    printf("%f", myNum);
    printf("%c", myGrade);
    printf("%d\n", myGrade);

    char letter ='B';
    printf("%c", letter);
    printf("%d\n", letter);

    char  myLetter = 'a';
    printf("%c", myLetter);
    printf("%d\n", myLetter);

    double myNumb = 19.99;
    printf("%lf\n", myNumb);

    float f1 = 35e3;
    double d1 = 12E4;
    printf("%f\n", f1);
    printf("%lf\n", d1);

    float mynumber = 3.14150;
    printf("%.2f\n", mynumber);

    printf("%.3f\n", mynumber);

    printf("%.0f", mynumber);
    return 0;

}



