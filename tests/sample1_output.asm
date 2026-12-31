.data
var_a: .word 0
var_arr: .space 24
var_n: .word 0

.text
.globl main
main:
li $t0, 4
addi $sp, $sp, -4
sw $t0, 0($sp)
li $t0, 5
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
lw $a0, 0($sp)
addi $sp, $sp, 4
li $v0, 1
syscall
li $a0, 10
li $v0, 11
syscall
li $t0, 10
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
li $t0, 3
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
lw $t1, 0($sp)
addi $sp, $sp, 4
lw $t0, 0($sp)
addi $sp, $sp, 4
mul $t2, $t0, $t1
addi $sp, $sp, -4
sw $t2, 0($sp)
lw $t0, 0($sp)
addi $sp, $sp, 4
sw $t0, var_a
lw $t0, var_a
addi $sp, $sp, -4
sw $t0, 0($sp)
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
li $t0, 7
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
lw $t1, 0($sp)
addi $sp, $sp, 4
lw $t0, 0($sp)
addi $sp, $sp, 4
sll $t0, $t0, 2
la $t2, var_arr
add $t2, $t2, $t0
sw $t1, 0($t2)
li $t0, 2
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
sll $t0, $t0, 2
la $t1, var_arr
add $t1, $t1, $t0
lw $t2, 0($t1)
addi $sp, $sp, -4
sw $t2, 0($sp)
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
li $t0, 2
addi $sp, $sp, -4
sw $t0, 0($sp)
lw $t1, 0($sp)
addi $sp, $sp, 4
lw $t0, 0($sp)
addi $sp, $sp, 4
slt $t2, $t0, $t1
addi $sp, $sp, -4
sw $t2, 0($sp)
lw $t0, 0($sp)
addi $sp, $sp, 4
beq $t0, $zero, tern_false_1
li $t0, 6
addi $sp, $sp, -4
sw $t0, 0($sp)
li $t0, 7
addi $sp, $sp, -4
sw $t0, 0($sp)
lw $t1, 0($sp)
addi $sp, $sp, 4
lw $t0, 0($sp)
addi $sp, $sp, 4
mul $t2, $t0, $t1
addi $sp, $sp, -4
sw $t2, 0($sp)
lw $t2, 0($sp)
addi $sp, $sp, 4
j tern_end_2
tern_false_1:
li $t0, 9
addi $sp, $sp, -4
sw $t0, 0($sp)
li $t0, 4
addi $sp, $sp, -4
sw $t0, 0($sp)
lw $t1, 0($sp)
addi $sp, $sp, 4
lw $t0, 0($sp)
addi $sp, $sp, 4
sub $t2, $t0, $t1
addi $sp, $sp, -4
sw $t2, 0($sp)
lw $t2, 0($sp)
addi $sp, $sp, 4
tern_end_2:
addi $sp, $sp, -4
sw $t2, 0($sp)
lw $a0, 0($sp)
addi $sp, $sp, 4
li $v0, 1
syscall
li $a0, 10
li $v0, 11
syscall
li $t0, 5
addi $sp, $sp, -4
sw $t0, 0($sp)
li $t0, 5
addi $sp, $sp, -4
sw $t0, 0($sp)
lw $t1, 0($sp)
addi $sp, $sp, 4
lw $t0, 0($sp)
addi $sp, $sp, 4
subu $t2, $t0, $t1
sltiu $t2, $t2, 1
addi $sp, $sp, -4
sw $t2, 0($sp)
lw $t0, 0($sp)
addi $sp, $sp, 4
beq $t0, $zero, tern_false_3
li $t0, 100
addi $sp, $sp, -4
sw $t0, 0($sp)
lw $t2, 0($sp)
addi $sp, $sp, 4
j tern_end_4
tern_false_3:
li $t0, 200
addi $sp, $sp, -4
sw $t0, 0($sp)
lw $t2, 0($sp)
addi $sp, $sp, 4
tern_end_4:
addi $sp, $sp, -4
sw $t2, 0($sp)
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
li $t0, 4
addi $sp, $sp, -4
sw $t0, 0($sp)
lw $t1, 0($sp)
addi $sp, $sp, 4
lw $t0, 0($sp)
addi $sp, $sp, 4
slt $t2, $t1, $t0
addi $sp, $sp, -4
sw $t2, 0($sp)
lw $t0, 0($sp)
addi $sp, $sp, 4
beq $t0, $zero, tern_false_5
li $t0, 111
addi $sp, $sp, -4
sw $t0, 0($sp)
lw $t2, 0($sp)
addi $sp, $sp, 4
j tern_end_6
tern_false_5:
li $t0, 222
addi $sp, $sp, -4
sw $t0, 0($sp)
lw $t2, 0($sp)
addi $sp, $sp, 4
tern_end_6:
addi $sp, $sp, -4
sw $t2, 0($sp)
lw $a0, 0($sp)
addi $sp, $sp, 4
li $v0, 1
syscall
li $a0, 10
li $v0, 11
syscall
li $t0, 8
addi $sp, $sp, -4
sw $t0, 0($sp)
lw $t0, 0($sp)
addi $sp, $sp, 4
sw $t0, var_n
lw $t0, var_n
addi $sp, $sp, -4
sw $t0, 0($sp)
li $t0, 2
addi $sp, $sp, -4
sw $t0, 0($sp)
li $t0, 3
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
mul $t2, $t0, $t1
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
