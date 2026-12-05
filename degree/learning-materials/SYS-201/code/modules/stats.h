#ifndef SYS201_STATS_H
#define SYS201_STATS_H

#include <stddef.h>
#include <stdint.h>

/*
 * Returns 1 on success and stores the result through result.
 * Returns 0 for an invalid argument or an int64_t overflow.
 * The caller retains ownership of values.
 */
int stats_sum_i32(const int *values, size_t length, int64_t *result);

#endif
