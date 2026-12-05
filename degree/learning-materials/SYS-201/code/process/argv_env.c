#include <errno.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>

int main(int argc, char *argv[])
{
    char *end = NULL;
    long parsed;
    const char *mode;

    if (argc != 2) {
        fprintf(stderr, "usage: %s INTEGER\n", argv[0]);
        return EXIT_FAILURE;
    }

    errno = 0;
    parsed = strtol(argv[1], &end, 10);
    if (errno == ERANGE || end == argv[1] || *end != '\0' ||
        parsed < INT_MIN || parsed > INT_MAX) {
        fputs("argument must be a valid int value\n", stderr);
        return EXIT_FAILURE;
    }

    mode = getenv("COURSE_MODE");
    printf("value: %ld\n", parsed);
    printf("COURSE_MODE: %s\n", mode != NULL ? mode : "(not set)");
    return EXIT_SUCCESS;
}
