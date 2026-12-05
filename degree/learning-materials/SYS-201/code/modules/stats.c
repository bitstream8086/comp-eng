#include "stats.h"

#include <stdint.h>

int stats_sum_i32(const int *values, size_t length, int64_t *result)
{
    int64_t total = 0;
    size_t i;

    if (result == NULL || (length > 0 && values == NULL)) {
        return 0;
    }

    for (i = 0; i < length; ++i) {
        const int64_t value = values[i];

        if (value > 0 && total > INT64_MAX - value) {
            return 0;
        }
        if (value < 0 && total < INT64_MIN - value) {
            return 0;
        }
        total += value;
    }

    *result = total;
    return 1;
}
