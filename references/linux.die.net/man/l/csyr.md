---
title: csyr(l) - Linux man pagetemu
source: "https://linux.die.net/man/l/csyr"
---

# csyr(l) - Linux man page

## Name

CSYR - performs the symmetric rank 1 operation A := alpha*x*( x' ) + A,

## Synopsis

SUBROUTINE CSYR(

UPLO, N, ALPHA, X, INCX, A, LDA )

CHARACTER

UPLO

INTEGER

INCX, LDA, N

COMPLEX

ALPHA

COMPLEX

A( LDA, * ), X( * )

## Purpose

CSYR performs the symmetric rank 1 operation where alpha is a complex scalar, x is an n element vector and A is an n by n symmetric matrix.

## Arguments

UPLO (input) CHARACTER*1

: On entry, UPLO specifies whether the upper or lower triangular part of the array A is to be referenced as follows: UPLO = 'U' or 'u' Only the upper triangular part of A is to be referenced. UPLO = 'L' or 'l' Only the lower triangular part of A is to be referenced. Unchanged on exit.

N (input) INTEGER
: On entry, N specifies the order of the matrix A. N must be at least zero. Unchanged on exit.

ALPHA (input) COMPLEX
: On entry, ALPHA specifies the scalar alpha. Unchanged on exit.

X (input) COMPLEX array, dimension at least
: ( 1 + ( N - 1 )*abs( INCX ) ). Before entry, the incremented array X must contain the N- element vector x. Unchanged on exit.

INCX (input) INTEGER
: On entry, INCX specifies the increment for the elements of X. INCX must not be zero. Unchanged on exit.

A (input/output) COMPLEX array, dimension ( LDA, N )
: Before entry, with UPLO = 'U' or 'u', the leading n by n upper triangular part of the array A must contain the upper triangular part of the symmetric matrix and the strictly lower triangular part of A is not referenced. On exit, the upper triangular part of the array A is overwritten by the upper triangular part of the updated matrix. Before entry, with UPLO = 'L' or 'l', the leading n by n lower triangular part of the array A must contain the lower triangular part of the symmetric matrix and the strictly upper triangular part of A is not referenced. On exit, the lower triangular part of the array A is overwritten by the lower triangular part of the updated matrix.

LDA (input) INTEGER
: On entry, LDA specifies the first dimension of A as declared in the calling (sub) program. LDA must be at least max( 1, N ). Unchanged on exit.

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEMQK9KZD06flfY1U_YmJNsI&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://mktimg.kwcdn.com/material-image/dpa/autotask/9358e43c-446b-11f1-853c-0a580aa82188_q100.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://mktimg.kwcdn.com/material-image/dpa/autotask/9358e43c-446b-11f1-853c-0a580aa82188_q100.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQbRxSRWGVPIHO3IuK7zDqh7Z5uJ4JuQJyngh76PON5RQuWseWBc6A3kFqgPEjpWbrDVlR9FNTgwD3VmGduHYiXL77SGA)