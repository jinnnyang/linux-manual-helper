---
title: dspgst(l) - Linux man pagetemu
source: "https://linux.die.net/man/l/dspgst"
---

# dspgst(l) - Linux man page

## Name

DSPGST - reduces a real symmetric-definite generalized eigenproblem to standard form, using packed storage

## Synopsis

SUBROUTINE DSPGST(

ITYPE, UPLO, N, AP, BP, INFO )

CHARACTER

UPLO

INTEGER

INFO, ITYPE, N

DOUBLE

PRECISION AP( * ), BP( * )

## Purpose

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEFpeuTg3oywcsJhShV5kdtM&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQlwTHfwZDQkTTeFPYVtV5p87EAtpF7tFof37B0bIYYYqJ78_H0pGn_WA8G2N9eCYnHrqD1OmWFGoktLlC8zhjLNdmZIw)

DSPGST reduces a real symmetric-definite generalized eigenproblem to standard form, using packed storage. If ITYPE = 1, the problem is A*x = lambda*B*x,  
and A is overwritten by inv(U**T)*A* **inv** (U) or **inv** (L)*A*inv(L**T) If ITYPE = 2 or 3, the problem is A*B*x = lambda*x or  
B*A*x = lambda*x, and A is overwritten by U*A*U**T or L**T*A*L. B must have been previously factorized as U**T*U or L*L**T by DPPTRF.

## Arguments

ITYPE (input) INTEGER

: = 1: compute inv(U**T)*A* **inv** (U) or **inv** (L)*A*inv(L**T);  
  = 2 or 3: compute U*A*U**T or L**T*A*L.

UPLO (input) CHARACTER*1
: = 'U': Upper triangle of A is stored and B is factored as U**T*U; = 'L': Lower triangle of A is stored and B is factored as L*L**T.

N (input) INTEGER
: The order of the matrices A and B. N >= 0.

AP (input/output) DOUBLE PRECISION array, dimension (N*(N+1)/2)
: On entry, the upper or lower triangle of the symmetric matrix A, packed columnwise in a linear array. The j-th column of A is stored in the array AP as follows: if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1<=i<=j; if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j<=i<=n. On exit, if INFO = 0, the transformed matrix, stored in the same format as A.

BP (input) DOUBLE PRECISION array, dimension (N*(N+1)/2)
: The triangular factor from the Cholesky factorization of B, stored in the same format as A, as returned by DPPTRF.

INFO (output) INTEGER
: = 0: successful exit  
  < 0: if INFO = -i, the i-th argument had an illegal value