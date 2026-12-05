.data
input_value: .word 0
result_value: .word 0

.text
.globl main
main:
    la   t0, input_value
    la   t1, result_value

    lw   t2, 0(t0)
    add  t3, t2, t2
    addi t4, t3, 0
    beq  t4, zero, taken
    addi t5, zero, 11
    jal  zero, finish

taken:
    addi t5, zero, 22

finish:
    sw   t5, 0(t1)

stop:
    jal  zero, stop
