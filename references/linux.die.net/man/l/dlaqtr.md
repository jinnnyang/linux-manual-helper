---
title: dlaqtr(l) - Linux man pagetemu
source: "https://linux.die.net/man/l/dlaqtr"
---

# dlaqtr(l) - Linux man page

## Name

DLAQTR - solves the real quasi-triangular system **op** (T)*p = scale*c, if LREAL = .TRUE

## Synopsis

SUBROUTINE DLAQTR(

LTRAN, LREAL, N, T, LDT, B, W, SCALE, X, WORK, INFO )

LOGICAL

LREAL, LTRAN

INTEGER

INFO, LDT, N

DOUBLE

PRECISION SCALE, W

DOUBLE

PRECISION B( * ), T( LDT, * ), WORK( * ), X( * )

## Purpose

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEAa-msiefbc-ANrjDWtnNIk&pixel=true) ![https://img.kwcdn.com/product/fancy/9f0e96a4-7bcc-4ed2-bf8d-0dd4cbbec032.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/9f0e96a4-7bcc-4ed2-bf8d-0dd4cbbec032.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/algo_check/auto/99def3b6457b842f3e98773b733849cb_1748555345323.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/algo_check/auto/99def3b6457b842f3e98773b733849cb_1748555345323.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

DLAQTR solves the real quasi-triangular system or the complex quasi-triangular systems  
op(T + iB)*(p+iq) = scale*(c+id), if LREAL = .FALSE. in real arithmetic, where T is upper quasi-triangular.  
If LREAL = .FALSE., then the first diagonal block of T must be 1 by 1, B is the specially structured matrix  
B = [ **b** (1) **b** (2) ... **b** (n) ]  
[ w ]  
[ w ]  
[ . ]  
[ w ]  
**op** (A) = A or A', A' denotes the conjugate transpose of  
matrix A.  
On input, X = [ c ]. On output, X = [ p ].  
[ d ] [ q ]  
This subroutine is designed for the condition number estimation in routine DTRSNA.

## Arguments

LTRAN (input) LOGICAL

: On entry, LTRAN specifies the option of conjugate transpose: = .FALSE., op(T+i*B) = T+i*B, = .TRUE., op(T+i*B) = (T+i*B)'.

LREAL (input) LOGICAL
: On entry, LREAL specifies the input matrix structure: = .FALSE., the input is complex = .TRUE., the input is real

N (input) INTEGER
: On entry, N specifies the order of T+i*B. N >= 0.

T (input) DOUBLE PRECISION array, dimension (LDT,N)
: On entry, T contains a matrix in Schur canonical form. If LREAL = .FALSE., then the first diagonal block of T mu be 1 by 1.

LDT (input) INTEGER
: The leading dimension of the matrix T. LDT >= max(1,N).

B (input) DOUBLE PRECISION array, dimension (N)
: On entry, B contains the elements to form the matrix B as described above. If LREAL = .TRUE., B is not referenced.

W (input) DOUBLE PRECISION
: On entry, W is the diagonal element of the matrix B. If LREAL = .TRUE., W is not referenced.

SCALE (output) DOUBLE PRECISION
: On exit, SCALE is the scale factor.

X (input/output) DOUBLE PRECISION array, dimension (2*N)
: On entry, X contains the right hand side of the system. On exit, X is overwritten by the solution.

WORK (workspace) DOUBLE PRECISION array, dimension (N)
INFO (output) INTEGER
: On exit, INFO is set to 0: successful exit.  
  1: the some diagonal 1 by 1 block has been perturbed by a small number SMIN to keep nonsingularity. 2: the some diagonal 2 by 2 block has been perturbed by a small number in DLALN2 to keep nonsingularity. NOTE: In the interests of speed, this routine does not check the inputs for errors.