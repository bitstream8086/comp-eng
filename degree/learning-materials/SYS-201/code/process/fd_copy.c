#define _POSIX_C_SOURCE 200809L

#include <errno.h>
#include <fcntl.h>
#include <stdio.h>
#include <string.h>
#include <unistd.h>

static int write_all(int descriptor, const unsigned char *buffer, size_t size)
{
    size_t offset = 0;

    while (offset < size) {
        const ssize_t written =
            write(descriptor, buffer + offset, size - offset);

        if (written < 0) {
            if (errno == EINTR) {
                continue;
            }
            return -1;
        }
        if (written == 0) {
            return -1;
        }
        offset += (size_t)written;
    }

    return 0;
}

int main(void)
{
    unsigned char buffer[256];
    int input_fd;
    int output_fd;
    int failed = 0;

    input_fd = open("input.txt", O_RDONLY);
    if (input_fd < 0) {
        fprintf(stderr, "open input.txt failed: %s\n", strerror(errno));
        return 1;
    }

    /*
     * O_EXCL ensures this exercise never overwrites an existing output file.
     * Run only in the dedicated course-code working directory.
     */
    output_fd = open("output.txt", O_WRONLY | O_CREAT | O_EXCL, 0600);
    if (output_fd < 0) {
        fprintf(stderr, "create output.txt failed: %s\n", strerror(errno));
        (void)close(input_fd);
        return 1;
    }

    for (;;) {
        const ssize_t received = read(input_fd, buffer, sizeof(buffer));

        if (received == 0) {
            break;
        }
        if (received < 0) {
            if (errno == EINTR) {
                continue;
            }
            fprintf(stderr, "read failed: %s\n", strerror(errno));
            failed = 1;
            break;
        }
        if (write_all(output_fd, buffer, (size_t)received) != 0) {
            fprintf(stderr, "write failed: %s\n", strerror(errno));
            failed = 1;
            break;
        }
    }

    if (close(input_fd) != 0) {
        fprintf(stderr, "close input failed: %s\n", strerror(errno));
        failed = 1;
    }
    if (close(output_fd) != 0) {
        fprintf(stderr, "close output failed: %s\n", strerror(errno));
        failed = 1;
    }

    if (!failed) {
        puts("copied the exercise fixture to output.txt");
    }
    return failed ? 1 : 0;
}
