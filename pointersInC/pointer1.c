#include <stdio.h> 


void divide(int *x, int * y, int by){
    *x /= by; 
    *y /= by;
}


int main() {
    printf("Enter the number: ");
    int age;

    
    scanf("%d", &age);

    printf("%d\n", age);

    int x  = 4500;
    int y = 900;

    printf("Enter the divided: ");
    int div;

    scanf("%d", &div );
    

    divide(&x, &y, div);
    printf("The result is: %d %d", x, y);

    return 0;

}

// Pointer parameters is to return multiple values  from a function. 
// The return keyword was used to return a value from the function, 
// however it can only return a single value.
// In case of pointer parameters, we can use any number of pointers and 
// set their values from the function . 

