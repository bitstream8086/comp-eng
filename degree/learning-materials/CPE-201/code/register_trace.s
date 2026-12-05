.text
.globl main
main:
    addi t0, zero, 7
    addi t1, zero, 3
    add  t2, t0, t1
    sub  t3, t2, t1
    and  t4, t0, t1
    or   t5, t0, t1
    xor  t6, t0, t1
done:
    jal  zero, done
