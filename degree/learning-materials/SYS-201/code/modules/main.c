#include "stats.h"

#include <inttypes.h>
#include <stdio.h>

int main(void)
{
    const int readings[] = { 14, -2, 31, 7 };
    const size_t count = sizeof(readings) / sizeof(readings[0]);
    int64_t total;

    if (!stats_sum_i32(readings, count, &total)) {
        fputs("could not calculate the sum\n", stderr);
        return 1;
    }

    printf("count: %zu\nsum: %" PRId64 "\n", count, total);
    return 0;
}
