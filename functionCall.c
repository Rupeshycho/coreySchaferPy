#include <stdio.h>

int main() {
    char name[50];

    printf("Enter the name: ");
    scanf("%40s", name);

    printf("Your name is: %s", name);
    printf("Enter your full name: ");
    fgets(name, sizeof(name), stdin);

    printf("Your name is %s", name);


}


