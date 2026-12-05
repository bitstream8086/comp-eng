.data
array_words: .word 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16

.text
.globl main
main:
    la   t0, array_words
    li   t1, 4
    addi s0, zero, 0

first_scan:
    beq  t1, zero, second_scan_setup
    lw   t2, 0(t0)
    add  s0, s0, t2
    addi t0, t0, 16
    addi t1, t1, -1
    jal  zero, first_scan

second_scan_setup:
    la   t0, array_words
    li   t1, 4

second_scan:
    beq  t1, zero, finished
    lw   t2, 0(t0)
    add  s0, s0, t2
    addi t0, t0, 16
    addi t1, t1, -1
    jal  zero, second_scan

finished:
    jal  zero, finished
