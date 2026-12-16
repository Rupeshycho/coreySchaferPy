#include <stdio.h> 

int main() {
    char name[50]; 

    fgets(name, 50, stdin); 

    printf("Hi .%s.", name);

    char desc[100];
//the %s format specifier can be used to take a string as input using the scanf() function  . 
//fgets() function can be used to take a line of text, that contains spaces
    fgets(desc, 100, stdin );

    return 0;


    char x[] = "Hello there";
//%s for for entire string and %c for a single character 
    printf("%c", x[4]);

    char x2[100];

    fgets(x2, 100, stdin);

    return 0;
}