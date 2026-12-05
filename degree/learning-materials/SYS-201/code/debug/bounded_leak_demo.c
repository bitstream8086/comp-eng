#include <stdio.h>
#include <stdlib.h>

/*
 * Deliberately bounded leak for the Memcheck demonstration.
 * This program allocates one small block, uses it, and omits free().
 * Do not copy this pattern into real programs.
 */

int main(void)
{
    int *values = malloc(4 * sizeof(*values));

    if (values == NULL) {
        fputs("allocation failed\n", stderr);
        return EXIT_FAILURE;
    }

    values[0] = 10;
    values[1] = 20;
    values[2] = 30;
    values[3] = 40;

    printf("first value: %d\n", values[0]);
    printf("last value: %d\n", values[3]);

    /* Intentional omission: free(values); Memcheck should report the block. */
    return EXIT_SUCCESS;
}
