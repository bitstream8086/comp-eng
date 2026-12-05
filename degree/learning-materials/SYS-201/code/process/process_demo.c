#define _POSIX_C_SOURCE 200809L

#include <errno.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/types.h>
#include <sys/wait.h>
#include <unistd.h>

int main(void)
{
    const pid_t child = fork();
    int status;
    pid_t waited;

    if (child < 0) {
        perror("fork");
        return EXIT_FAILURE;
    }

    if (child == 0) {
        printf("child process: pid=%ld\n", (long)getpid());
        fflush(stdout);
        _exit(7);
    }

    do {
        waited = waitpid(child, &status, 0);
    } while (waited < 0 && errno == EINTR);

    if (waited < 0) {
        perror("waitpid");
        return EXIT_FAILURE;
    }

    if (WIFEXITED(status)) {
        printf("child %ld exited with status %d\n",
               (long)waited, WEXITSTATUS(status));
    } else {
        puts("child did not exit normally");
    }

    return EXIT_SUCCESS;
}
