#include <stdio.h> 
#include <stdlib.h> 
#include <uinstd.h> 
#include <time.h> 

int main(void) {
    //gets process ID 
    pid_t my_pid = getpid(); 
    pid_t my_ppid = getppid(); 

    //get current time 
    time_t current_time = time(NULL); 
    struct tm*time_info = localtime(&current_time); 

    //format and display information 
    printf("===Process Informatioin===\n");
    printf("My process ID (PID): $d\n", my_pid) ; 
    printf("Parent Process ID: %d\n", my_ppid); 

    printf("Current Time: %s", asctime(time_info)); 

    printf("Executable Path: /proc/self/exe\n");

    return 0; 

}