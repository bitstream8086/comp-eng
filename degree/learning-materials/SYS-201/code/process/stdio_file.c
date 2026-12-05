#include <errno.h>
#include <stdio.h>
#include <string.h>

int main(void)
{
    FILE *input;
    FILE *output;
    char line[128];
    size_t lines = 0;

    input = fopen("input.txt", "r");
    if (input == NULL) {
        fprintf(stderr, "cannot open input.txt: %s\n", strerror(errno));
        return 1;
    }

    while (fgets(line, sizeof(line), input) != NULL) {
        ++lines;
    }

    if (ferror(input)) {
        fprintf(stderr, "error while reading input.txt: %s\n",
                strerror(errno));
        (void)fclose(input);
        return 1;
    }

    if (fclose(input) != 0) {
        fprintf(stderr, "error closing input.txt: %s\n", strerror(errno));
        return 1;
    }

    output = fopen("summary.txt", "w");
    if (output == NULL) {
        fprintf(stderr, "cannot create summary.txt: %s\n",
                strerror(errno));
        return 1;
    }

    if (fprintf(output, "input records read: %zu\n", lines) < 0) {
        fprintf(stderr, "error writing summary.txt: %s\n",
                strerror(errno));
        (void)fclose(output);
        return 1;
    }

    if (fclose(output) != 0) {
        fprintf(stderr, "error closing summary.txt: %s\n", strerror(errno));
        return 1;
    }

    printf("wrote summary for %zu input records\n", lines);
    return 0;
}
