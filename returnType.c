#include <stdio.h> 

void sum (int x, int y){
    printf("%d", x+y);
}

int main() {
    sum(12, 56);
    char name[] = "Rupesh";
    int age = 24; 
    printf("%p\n", &age);
    printf("%p\n", &name );
    printf("---Pointers---");

    int age2 = 24; 
    int* p2= &age2; 

    printf("%d", *p2);
    return 0; 


}

//Memory : Eacch variable in the memory has its unique address. 
// The address of a variable can be accessed using the & operator. 
// For example, let's create a sample variable, assign it value, then output its memory address.


//Note: That the format sspecifier for hexadecimals is %p. 

//The asterisk * is also used to access the value  stored at  a  memory address 

//It is called the dereference operator. 

