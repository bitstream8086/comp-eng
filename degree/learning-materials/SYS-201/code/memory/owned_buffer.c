#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

int main(void)
{
    const size_t count = 8;
    int *values;
    size_t i;
    long total = 0;

    if (count > SIZE_MAX / sizeof(*values)) {
        fputs("requested array is too large\n", stderr);
        return EXIT_FAILURE;
    }

    values = malloc(count * sizeof(*values));
    if (values == NULL) {
        fputs("allocation failed\n", stderr);
        return EXIT_FAILURE;
    }

    for (i = 0; i < count; ++i) {
        values[i] = (int)(i + 1);
        total += values[i];
    }

    printf("elements: %zu\nsum: %ld\n", count, total);

    free(values);
    values = NULL;
    return EXIT_SUCCESS;
}
