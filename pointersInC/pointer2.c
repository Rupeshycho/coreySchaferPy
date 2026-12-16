#include <stdio.h> 

void divide ( int *x, int* y, int by){
    *x/= by;
    *y /= by;
}

int main() {
    int x = 900;
    int y = 90;

    divide(&x, &y, 10);

    printf("The result is : %d %d", x , y);
    return 0;

}