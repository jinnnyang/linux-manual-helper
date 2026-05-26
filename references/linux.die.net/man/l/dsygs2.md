---
title: dsygs2(l) - Linux man pagetemu
source: "https://linux.die.net/man/l/dsygs2"
---

# dsygs2(l) - Linux man page

## Name

DSYGS2 - reduces a real symmetric-definite generalized eigenproblem to standard form

## Synopsis

SUBROUTINE DSYGS2(

ITYPE, UPLO, N, A, LDA, B, LDB, INFO )

CHARACTER

UPLO

INTEGER

INFO, ITYPE, LDA, LDB, N

DOUBLE

PRECISION A( LDA, * ), B( LDB, * )

## Purpose

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEFxF1Smp87oxiGbKI-MbUq0&pixel=true) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/ca66420c-10ac-4a1b-9817-b621a9af084b.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/ca66420c-10ac-4a1b-9817-b621a9af084b.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d65267f2-19b1-4626-8181-a16625620d7f.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d65267f2-19b1-4626-8181-a16625620d7f.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT7G623jxonQx9Iyk-wMEXckqiCiI6e8V1isj_FZ49syOAr9jEUL3LUhMcWeE7q0EWvB6YIX-2ukCowSddt8arqBCtkDg)

DSYGS2 reduces a real symmetric-definite generalized eigenproblem to standard form. If ITYPE = 1, the problem is A*x = lambda*B*x,  
and A is overwritten by inv(U')*A* **inv** (U) or **inv** (L)*A*inv(L') If ITYPE = 2 or 3, the problem is A*B*x = lambda*x or  
B*A*x = lambda*x, and A is overwritten by U*A*U' or L'*A*L. B must have been previously factorized as U'*U or L*L' by DPOTRF.

## Arguments

ITYPE (input) INTEGER

: = 1: compute inv(U')*A* **inv** (U) or **inv** (L)*A*inv(L');  
  = 2 or 3: compute U*A*U' or L'*A*L.

UPLO (input) CHARACTER*1
: Specifies whether the upper or lower triangular part of the symmetric matrix A is stored, and how B has been factorized. = 'U': Upper triangular  
  = 'L': Lower triangular

N (input) INTEGER
: The order of the matrices A and B. N >= 0.

A (input/output) DOUBLE PRECISION array, dimension (LDA,N)
: On entry, the symmetric matrix A. If UPLO = 'U', the leading n by n upper triangular part of A contains the upper triangular part of the matrix A, and the strictly lower triangular part of A is not referenced. If UPLO = 'L', the leading n by n lower triangular part of A contains the lower triangular part of the matrix A, and the strictly upper triangular part of A is not referenced. On exit, if INFO = 0, the transformed matrix, stored in the same format as A.

LDA (input) INTEGER
: The leading dimension of the array A. LDA >= max(1,N).

B (input) DOUBLE PRECISION array, dimension (LDB,N)
: The triangular factor from the Cholesky factorization of B, as returned by DPOTRF.

LDB (input) INTEGER
: The leading dimension of the array B. LDB >= max(1,N).

INFO (output) INTEGER
: = 0: successful exit.  
  < 0: if INFO = -i, the i-th argument had an illegal value.