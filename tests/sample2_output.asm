.data
var_n: .word 0
var___ret_calc_1: .word 0
var_i: .word 0
var_total: .word 0

.text
.globl main
func_calc:
addi $sp, $sp, -4
sw $ra, 0($sp)
sw $a0, var_n
sw $zero, var___ret_calc_1
lw $t0, var_n
addi $sp, $sp, -4
sw $t0, 0($sp)
li $t0, 1
addi $sp, $sp, -4
sw $t0, 0($sp)
lw $t1, 0($sp)
addi $sp, $sp, 4
lw $t0, 0($sp)
addi $sp, $sp, 4
slt $t2, $t1, $t0
xori $t2, $t2, 1
addi $sp, $sp, -4
sw $t2, 0($sp)
lw $t0, 0($sp)
addi $sp, $sp, 4
beq $t0, $zero, else_2
li $t0, 1
addi $sp, $sp, -4
sw $t0, 0($sp)
lw $t0, 0($sp)
addi $sp, $sp, 4
sw $t0, var___ret_calc_1
j epilogue_calc_1
j endif_3
else_2:
endif_3:
lw $t0, var_n
addi $sp, $sp, -4
sw $t0, 0($sp)
li $t0, 3
addi $sp, $sp, -4
sw $t0, 0($sp)
lw $t1, 0($sp)
addi $sp, $sp, 4
lw $t0, 0($sp)
addi $sp, $sp, 4
mul $t2, $t0, $t1
addi $sp, $sp, -4
sw $t2, 0($sp)
li $t0, 2
addi $sp, $sp, -4
sw $t0, 0($sp)
lw $t1, 0($sp)
addi $sp, $sp, 4
lw $t0, 0($sp)
addi $sp, $sp, 4
add $t2, $t0, $t1
addi $sp, $sp, -4
sw $t2, 0($sp)
lw $t0, 0($sp)
addi $sp, $sp, 4
sw $t0, var___ret_calc_1
j epilogue_calc_1
epilogue_calc_1:
lw $v0, var___ret_calc_1
lw $ra, 0($sp)
addi $sp, $sp, 4
jr $ra
main:
li $t0, 1
addi $sp, $sp, -4
sw $t0, 0($sp)
li $t0, 1
addi $sp, $sp, -4
sw $t0, 0($sp)
lw $t1, 0($sp)
addi $sp, $sp, 4
lw $t0, 0($sp)
addi $sp, $sp, 4
add $t2, $t0, $t1
addi $sp, $sp, -4
sw $t2, 0($sp)
lw $t0, 0($sp)
addi $sp, $sp, 4
sw $t0, var_i
li $t0, 0
addi $sp, $sp, -4
sw $t0, 0($sp)
lw $t0, 0($sp)
addi $sp, $sp, 4
sw $t0, var_total
while_start_4:
lw $t0, var_i
addi $sp, $sp, -4
sw $t0, 0($sp)
li $t0, 2
addi $sp, $sp, -4
sw $t0, 0($sp)
li $t0, 4
addi $sp, $sp, -4
sw $t0, 0($sp)
lw $t1, 0($sp)
addi $sp, $sp, 4
lw $t0, 0($sp)
addi $sp, $sp, 4
mul $t2, $t0, $t1
addi $sp, $sp, -4
sw $t2, 0($sp)
lw $t1, 0($sp)
addi $sp, $sp, 4
lw $t0, 0($sp)
addi $sp, $sp, 4
slt $t2, $t0, $t1
addi $sp, $sp, -4
sw $t2, 0($sp)
lw $t0, 0($sp)
addi $sp, $sp, 4
beq $t0, $zero, while_end_5
lw $t0, var_total
addi $sp, $sp, -4
sw $t0, 0($sp)
lw $t0, var_i
addi $sp, $sp, -4
sw $t0, 0($sp)
li $t0, 2
addi $sp, $sp, -4
sw $t0, 0($sp)
lw $t1, 0($sp)
addi $sp, $sp, 4
lw $t0, 0($sp)
addi $sp, $sp, 4
mul $t2, $t0, $t1
addi $sp, $sp, -4
sw $t2, 0($sp)
li $t0, 1
addi $sp, $sp, -4
sw $t0, 0($sp)
lw $t1, 0($sp)
addi $sp, $sp, 4
lw $t0, 0($sp)
addi $sp, $sp, 4
add $t2, $t0, $t1
addi $sp, $sp, -4
sw $t2, 0($sp)
lw $t1, 0($sp)
addi $sp, $sp, 4
lw $t0, 0($sp)
addi $sp, $sp, 4
add $t2, $t0, $t1
addi $sp, $sp, -4
sw $t2, 0($sp)
lw $t0, 0($sp)
addi $sp, $sp, 4
sw $t0, var_total
lw $t0, var_i
addi $sp, $sp, -4
sw $t0, 0($sp)
li $t0, 1
addi $sp, $sp, -4
sw $t0, 0($sp)
lw $t1, 0($sp)
addi $sp, $sp, 4
lw $t0, 0($sp)
addi $sp, $sp, 4
add $t2, $t0, $t1
addi $sp, $sp, -4
sw $t2, 0($sp)
lw $t0, 0($sp)
addi $sp, $sp, 4
sw $t0, var_i
j while_start_4
while_end_5:
lw $t0, var_total
addi $sp, $sp, -4
sw $t0, 0($sp)
lw $a0, 0($sp)
addi $sp, $sp, 4
li $v0, 1
syscall
li $a0, 10
li $v0, 11
syscall
li $t0, 3
addi $sp, $sp, -4
sw $t0, 0($sp)
li $t0, 2
addi $sp, $sp, -4
sw $t0, 0($sp)
lw $t1, 0($sp)
addi $sp, $sp, 4
lw $t0, 0($sp)
addi $sp, $sp, 4
add $t2, $t0, $t1
addi $sp, $sp, -4
sw $t2, 0($sp)
lw $a0, 0($sp)
addi $sp, $sp, 4
jal func_calc
addi $sp, $sp, -4
sw $v0, 0($sp)
lw $a0, 0($sp)
addi $sp, $sp, 4
li $v0, 1
syscall
li $a0, 10
li $v0, 11
syscall
li $t0, 1
addi $sp, $sp, -4
sw $t0, 0($sp)
li $t0, 0
addi $sp, $sp, -4
sw $t0, 0($sp)
lw $t1, 0($sp)
addi $sp, $sp, 4
lw $t0, 0($sp)
addi $sp, $sp, 4
add $t2, $t0, $t1
addi $sp, $sp, -4
sw $t2, 0($sp)
lw $t0, 0($sp)
addi $sp, $sp, 4
sw $t0, var_i
for_start_6:
lw $t0, var_i
addi $sp, $sp, -4
sw $t0, 0($sp)
li $t0, 1
addi $sp, $sp, -4
sw $t0, 0($sp)
li $t0, 1
addi $sp, $sp, -4
sw $t0, 0($sp)
lw $t1, 0($sp)
addi $sp, $sp, 4
lw $t0, 0($sp)
addi $sp, $sp, 4
sub $t2, $t0, $t1
addi $sp, $sp, -4
sw $t2, 0($sp)
lw $t1, 0($sp)
addi $sp, $sp, 4
lw $t0, 0($sp)
addi $sp, $sp, 4
slt $t2, $t0, $t1
addi $sp, $sp, -4
sw $t2, 0($sp)
lw $t0, 0($sp)
addi $sp, $sp, 4
beq $t0, $zero, for_end_7
li $t0, 999
addi $sp, $sp, -4
sw $t0, 0($sp)
lw $a0, 0($sp)
addi $sp, $sp, 4
li $v0, 1
syscall
li $a0, 10
li $v0, 11
syscall
lw $t0, var_i
addi $sp, $sp, -4
sw $t0, 0($sp)
li $t0, 1
addi $sp, $sp, -4
sw $t0, 0($sp)
lw $t1, 0($sp)
addi $sp, $sp, 4
lw $t0, 0($sp)
addi $sp, $sp, 4
add $t2, $t0, $t1
addi $sp, $sp, -4
sw $t2, 0($sp)
lw $t0, 0($sp)
addi $sp, $sp, 4
sw $t0, var_i
j for_start_6
for_end_7:
li $t0, 10
addi $sp, $sp, -4
sw $t0, 0($sp)
li $t0, 5
addi $sp, $sp, -4
sw $t0, 0($sp)
lw $t1, 0($sp)
addi $sp, $sp, 4
lw $t0, 0($sp)
addi $sp, $sp, 4
add $t2, $t0, $t1
addi $sp, $sp, -4
sw $t2, 0($sp)
li $t0, 3
addi $sp, $sp, -4
sw $t0, 0($sp)
li $t0, 2
addi $sp, $sp, -4
sw $t0, 0($sp)
lw $t1, 0($sp)
addi $sp, $sp, 4
lw $t0, 0($sp)
addi $sp, $sp, 4
mul $t2, $t0, $t1
addi $sp, $sp, -4
sw $t2, 0($sp)
lw $t1, 0($sp)
addi $sp, $sp, 4
lw $t0, 0($sp)
addi $sp, $sp, 4
sub $t2, $t0, $t1
addi $sp, $sp, -4
sw $t2, 0($sp)
lw $a0, 0($sp)
addi $sp, $sp, 4
li $v0, 1
syscall
li $a0, 10
li $v0, 11
syscall
li $v0, 10
syscall
