#include <stdio.h>
 
int main(){
    for(int i = 2; i<= 100; i+=2){
        printf("%d \n", i );
    }

    for (int i = 3; i<= 10; i+=3){
        printf("%d", i);
    
    }

    for(int i =1; i<10; i++){
        if(i ==5){
            break;
        }
        printf("%d\n",i);
    }

    for (int i =1; i<10; i++){
        if(i ==5){
            continue;
        }
        printf("%d \n", i);
    }

    for (int x =3; x<10; x++){
        if (x ==5){
            continue;
        }
        if(x ==7){
            break;
        }
        printf("%d\n",x);
    }
    
    
    return 0;

}