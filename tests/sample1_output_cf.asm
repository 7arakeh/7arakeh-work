.data
var_a: .word 0
var_arr: .space 24
var_n: .word 0

.text
.globl main
main:
li $t0, 22
addi $sp, $sp, -4
sw $t0, 0($sp)
lw $a0, 0($sp)
addi $sp, $sp, 4
li $v0, 1
syscall
li $a0, 10
li $v0, 11
syscall
li $t0, 48
addi $sp, $sp, -4
sw $t0, 0($sp)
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
li $t0, 3
addi $sp, $sp, -4
sw $t0, 0($sp)
li $t0, 21
addi $sp, $sp, -4
sw $t0, 0($sp)
lw $t1, 0($sp)
addi $sp, $sp, 4
lw $t0, 0($sp)
addi $sp, $sp, 4
sll $t0, $t0, 2
la $t2, var_arr
add $t2, $t2, $t0
sw $t1, 0($t2)
li $t0, 3
addi $sp, $sp, -4
sw $t0, 0($sp)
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
li $t0, 42
addi $sp, $sp, -4
sw $t0, 0($sp)
lw $a0, 0($sp)
addi $sp, $sp, 4
li $v0, 1
syscall
li $a0, 10
li $v0, 11
syscall
li $t0, 100
addi $sp, $sp, -4
sw $t0, 0($sp)
lw $a0, 0($sp)
addi $sp, $sp, 4
li $v0, 1
syscall
li $a0, 10
li $v0, 11
syscall
li $t0, 222
addi $sp, $sp, -4
sw $t0, 0($sp)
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
lw $a0, 0($sp)
addi $sp, $sp, 4
li $v0, 1
syscall
li $a0, 10
li $v0, 11
syscall
li $v0, 10
syscall
