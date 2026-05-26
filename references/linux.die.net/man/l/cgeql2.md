---
title: cgeql2(l) - Linux man pagetemu
source: "https://linux.die.net/man/l/cgeql2"
---

# cgeql2(l) - Linux man page

## Name

CGEQL2 - computes a QL factorization of a complex m by n matrix A

## Synopsis

SUBROUTINE CGEQL2(

M, N, A, LDA, TAU, WORK, INFO )

INTEGER

INFO, LDA, M, N

COMPLEX

A( LDA, * ), TAU( * ), WORK( * )

## Purpose

CGEQL2 computes a QL factorization of a complex m by n matrix A: A = Q * L.

## Arguments

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDm70dn8fHio--ScHKyPAAs&pixel=true) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/3479c51c64e9415692967e14534f0f12-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/3479c51c64e9415692967e14534f0f12-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSgaD2DQMLjJQJJZwlclVCIBk9c4UkNijfNmzMdlcZvXx0jT98bNLoyR1frfXDCbzazaihUgyGyl1hDj1pVupZQvTEwhA)

M (input) INTEGER

: The number of rows of the matrix A. M >= 0.

N (input) INTEGER
: The number of columns of the matrix A. N >= 0.

A (input/output) COMPLEX array, dimension (LDA,N)
: On entry, the m by n matrix A. On exit, if m >= n, the lower triangle of the subarray A(m-n+1:m,1:n) contains the n by n lower triangular matrix L; if m <= n, the elements on and below the (n-m)-th superdiagonal contain the m by n lower trapezoidal matrix L; the remaining elements, with the array TAU, represent the unitary matrix Q as a product of elementary reflectors (see Further Details). LDA (input) INTEGER The leading dimension of the array A. LDA >= max(1,M).

TAU (output) COMPLEX array, dimension (min(M,N))
: The scalar factors of the elementary reflectors (see Further Details).

WORK (workspace) COMPLEX array, dimension (N)
INFO (output) INTEGER
: = 0: successful exit  
  < 0: if INFO = -i, the i-th argument had an illegal value

## Further Details

The matrix Q is represented as a product of elementary reflectors Q = **H** (k) . . . **H** (2) **H** (1), where k = min(m,n).  
Each **H** (i) has the form  
**H** (i) = I - tau * v * v'  
where tau is a complex scalar, and v is a complex vector with v(m-k+i+1:m) = 0 and v(m-k+i) = 1; v(1:m-k+i-1) is stored on exit in A(1:m-k+i-1,n-k+i), and tau in **TAU** (i).