---
title: dlarfb(l) - Linux man pagetemu
source: "https://linux.die.net/man/l/dlarfb"
---

# dlarfb(l) - Linux man page

## Name

DLARFB - applies a real block reflector H or its transpose H' to a real m by n matrix C, from either the left or the right

## Synopsis

SUBROUTINE DLARFB(

SIDE, TRANS, DIRECT, STOREV, M, N, K, V, LDV, T, LDT, C, LDC, WORK, LDWORK )

IMPLICIT

NONE

CHARACTER

DIRECT, SIDE, STOREV, TRANS

INTEGER

K, LDC, LDT, LDV, LDWORK, M, N

DOUBLE

PRECISION C( LDC, * ), T( LDT, * ), V( LDV, * ), WORK( LDWORK, * )

## Purpose

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEJ0TMRCalSGDaG_Iz6c0dJY&pixel=true) ![https://img.kwcdn.com/product/fancy/0801fb79-b14c-493d-af8e-fb59fde4a239.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/0801fb79-b14c-493d-af8e-fb59fde4a239.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/9f0e96a4-7bcc-4ed2-bf8d-0dd4cbbec032.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/9f0e96a4-7bcc-4ed2-bf8d-0dd4cbbec032.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/4692fb1c-7ae6-44c3-ac81-c40df1fbbb86.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/4692fb1c-7ae6-44c3-ac81-c40df1fbbb86.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

DLARFB applies a real block reflector H or its transpose H' to a real m by n matrix C, from either the left or the right.

## Arguments

SIDE (input) CHARACTER*1

: = 'L': apply H or H' from the Left  
  = 'R': apply H or H' from the Right

TRANS (input) CHARACTER*1
: = 'N': apply H (No transpose)  
  = 'T': apply H' (Transpose)

DIRECT (input) CHARACTER*1
: Indicates how H is formed from a product of elementary reflectors = 'F': H = **H** (1) **H** (2) . . . **H** (k) (Forward)  
  = 'B': H = **H** (k) . . . **H** (2) **H** (1) (Backward)

STOREV (input) CHARACTER*1
: Indicates how the vectors which define the elementary reflectors are stored:  
  = 'C': Columnwise  
  = 'R': Rowwise

M (input) INTEGER
: The number of rows of the matrix C.

N (input) INTEGER
: The number of columns of the matrix C.

K (input) INTEGER
: The order of the matrix T (= the number of elementary reflectors whose product defines the block reflector).

V (input) DOUBLE PRECISION array, dimension
: (LDV,K) if STOREV = 'C' (LDV,M) if STOREV = 'R' and SIDE = 'L' (LDV,N) if STOREV = 'R' and SIDE = 'R' The matrix V. See further details.

LDV (input) INTEGER
: The leading dimension of the array V. If STOREV = 'C' and SIDE = 'L', LDV >= max(1,M); if STOREV = 'C' and SIDE = 'R', LDV >= max(1,N); if STOREV = 'R', LDV >= K.

T (input) DOUBLE PRECISION array, dimension (LDT,K)
: The triangular k by k matrix T in the representation of the block reflector.

LDT (input) INTEGER
: The leading dimension of the array T. LDT >= K.

C (input/output) DOUBLE PRECISION array, dimension (LDC,N)
: On entry, the m by n matrix C. On exit, C is overwritten by H*C or H'*C or C*H or C*H'.

LDC (input) INTEGER
: The leading dimension of the array C. LDA >= max(1,M).

WORK (workspace) DOUBLE PRECISION array, dimension (LDWORK,K)
LDWORK (input) INTEGER
: The leading dimension of the array WORK. If SIDE = 'L', LDWORK >= max(1,N); if SIDE = 'R', LDWORK >= max(1,M).