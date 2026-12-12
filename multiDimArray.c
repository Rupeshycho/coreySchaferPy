#include <stdio.h> 

int main(){

    int ages[] = {31,18, 24, 55, 29};

    printf("--single dimension Array--\n");
    for(int i = 0; i<5;i++){
        printf("%d\n", ages[i]);
    }


//age[2][4] = Two Rows and 4 Columns
    int age[2][4] ={
        {1,2,3,4},
        {5,6,7,8}
    };
    
    printf("Multidimensional Array {{},{}}\n");

    for (int i = 0; i<2;i++){
        for(int j = 0 ; j<4;j++){
            printf("%d", age[i][j]);
        }
        printf("\n");
    }
        return 0;

}