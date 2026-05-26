---
title: zgebak(l) - Linux man pagetemu
source: "https://linux.die.net/man/l/zgebak"
---

# zgebak(l) - Linux man page

## Name

ZGEBAK - forms the right or left eigenvectors of a complex general matrix by backward transformation on the computed eigenvectors of the balanced matrix output by ZGEBAL

## Synopsis

SUBROUTINE ZGEBAK(

JOB, SIDE, N, ILO, IHI, SCALE, M, V, LDV, INFO )

CHARACTER

JOB, SIDE

INTEGER

IHI, ILO, INFO, LDV, M, N

DOUBLE

PRECISION SCALE( * )

COMPLEX*16

V( LDV, * )

## Purpose

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEPeQODzr74STHGB6j3bAqQs&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d65267f2-19b1-4626-8181-a16625620d7f.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d65267f2-19b1-4626-8181-a16625620d7f.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSraANCyJluN-FnHRsqL67N4McRl1rQJ37ckcG2GC2HRJs_zWpNM5Pb2QStSgRLBSVNCrU2oYHk8hM_iqW-jrMHyWqSJA)

ZGEBAK forms the right or left eigenvectors of a complex general matrix by backward transformation on the computed eigenvectors of the balanced matrix output by ZGEBAL.

## Arguments

JOB (input) CHARACTER*1

: Specifies the type of backward transformation required: = 'N', do nothing, return immediately; = 'P', do backward transformation for permutation only; = 'S', do backward transformation for scaling only; = 'B', do backward transformations for both permutation and scaling. JOB must be the same as the argument JOB supplied to ZGEBAL.

SIDE (input) CHARACTER*1
: = 'R': V contains right eigenvectors;  
  = 'L': V contains left eigenvectors.

N (input) INTEGER
: The number of rows of the matrix V. N >= 0.

ILO (input) INTEGER
: IHI (input) INTEGER The integers ILO and IHI determined by ZGEBAL. 1 <= ILO <= IHI <= N, if N > 0; ILO=1 and IHI=0, if N=0.

SCALE (input) DOUBLE PRECISION array, dimension (N)
: Details of the permutation and scaling factors, as returned by ZGEBAL.

M (input) INTEGER
: The number of columns of the matrix V. M >= 0.

V (input/output) COMPLEX*16 array, dimension (LDV,M)
: On entry, the matrix of right or left eigenvectors to be transformed, as returned by ZHSEIN or ZTREVC. On exit, V is overwritten by the transformed eigenvectors.

LDV (input) INTEGER
: The leading dimension of the array V. LDV >= max(1,N).

INFO (output) INTEGER
: = 0: successful exit  
  < 0: if INFO = -i, the i-th argument had an illegal value.