.data
values:     .word 3, 5, 7, 9
sum_result: .word 0

.text
.globl main
main:
    la   t0, values
    li   t1, 4
    addi t2, zero, 0

sum_loop:
    beq  t1, zero, finished
    lw   t3, 0(t0)
    add  t2, t2, t3
    addi t0, t0, 4
    addi t1, t1, -1
    jal  zero, sum_loop

finished:
    la   t4, sum_result
    sw   t2, 0(t4)

stop:
    jal  zero, stop
