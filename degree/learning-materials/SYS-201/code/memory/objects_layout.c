#include <limits.h>
#include <stddef.h>
#include <stdio.h>

struct Record {
    char tag;
    int count;
    double value;
};

int main(void)
{
    int values[4] = { 3, 5, 7, 9 };
    struct Record record = { 'A', 4, 2.5 };
    const unsigned char *representation =
        (const unsigned char *)&record;
    size_t i;

    printf("CHAR_BIT: %d\n", CHAR_BIT);
    printf("sizeof(char): %zu\n", sizeof(char));
    printf("sizeof(int): %zu\n", sizeof(int));
    printf("sizeof(void *): %zu\n", sizeof(void *));
    printf("sizeof(values): %zu\n", sizeof(values));
    printf("element count: %zu\n",
           sizeof(values) / sizeof(values[0]));

    printf("sizeof(struct Record): %zu\n", sizeof(record));
    printf("_Alignof(struct Record): %zu\n",
           _Alignof(struct Record));
    printf("offset(tag): %zu\n", offsetof(struct Record, tag));
    printf("offset(count): %zu\n", offsetof(struct Record, count));
    printf("offset(value): %zu\n", offsetof(struct Record, value));

    printf("values[0] address: %p\n", (void *)&values[0]);
    printf("values[1] address: %p\n", (void *)&values[1]);

    printf("object representation bytes (host-specific):");
    for (i = 0; i < sizeof(record); ++i) {
        printf(" %02X", (unsigned int)representation[i]);
    }
    putchar('\n');

    return 0;
}
