#include <stddef.h>
#include <stdio.h>

static int sum_values(const int *values, size_t length)
{
    int total = 0;
    size_t i;

    for (i = 0; i < length; ++i) {
        total += values[i];
    }
    return total;
}

int main(void)
{
    const int values[] = { 3, 5, 7, 9 };
    const size_t length = sizeof(values) / sizeof(values[0]);
    const int *cursor = values;
    size_t i;

    for (i = 0; i < length; ++i) {
        printf("element %zu = %d at %p\n",
               i, *(cursor + i), (const void *)(cursor + i));
    }

    printf("sum = %d\n", sum_values(values, length));
    return 0;
}
