#include <stdio.h> 

int main() {
    char text[] = "Some text\n";
    printf("%s",text);

    char name[] = "James";

    int age =42; 

    printf("%s is %d years old.  \n", name, age);


    char name2[50]; 

    printf("Enter your name(First word Prioritize): \n");

    //%Ns  maximum n character 
    scanf("%15s", name2);

    printf("Your name is: %s\n",name2);

    char name3[50]; 

    fgets(name3, 50, stdin);

    printf("Hi %s.\n", name3);

    return 0;
}





