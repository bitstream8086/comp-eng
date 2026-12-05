#include <stddef.h>
#include <stdio.h>

static int maximum_value(const int *values, size_t length)
{
    size_t i;
    int maximum;

    if (values == NULL || length == 0) {
        return 0;
    }
    if (length < 2) {
        return values[0];
    }

    /* Intentional safe logic defect for the GDB exercise:
       the first element is skipped during initialisation. */
    maximum = values[1];

    for (i = 2; i < length; ++i) {
        if (values[i] > maximum) {
            maximum = values[i];
        }
    }
    return maximum;
}

int main(void)
{
    const int readings[] = { 91, 4, 12, 7, 23 };
    const size_t count = sizeof(readings) / sizeof(readings[0]);

    printf("maximum: %d\n", maximum_value(readings, count));
    return 0;
}
