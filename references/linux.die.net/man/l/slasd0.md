---
title: slasd0(l) - Linux man pagetemu
source: "https://linux.die.net/man/l/slasd0"
---

# slasd0(l) - Linux man page

## Name

SLASD0 - a divide and conquer approach, SLASD0 computes the singular value decomposition (SVD) of a real upper bidiagonal N-by-M matrix B with diagonal D and offdiagonal E, where M = N + SQRE

## Synopsis

SUBROUTINE SLASD0(

N, SQRE, D, E, U, LDU, VT, LDVT, SMLSIZ, IWORK, WORK, INFO )

INTEGER

INFO, LDU, LDVT, N, SMLSIZ, SQRE

INTEGER

IWORK( * )

REAL

D( * ), E( * ), U( LDU, * ), VT( LDVT, * ), WORK( * )

## Purpose

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEHqGKp69N8lklTjn1vWjnXg&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ2u_II6P_tL9kxNhqu6meJJsh153_gCNsalpwYjsT1BGX2PbSje6B1iKa1vbFUtvrLeyrrJswAn080hKFK57z2arnwJQ)

Using a divide and conquer approach, SLASD0 computes the singular value decomposition (SVD) of a real upper bidiagonal N-by-M matrix B with diagonal D and offdiagonal E, where M = N + SQRE. The algorithm computes orthogonal matrices U and VT such that B = U * S * VT. The singular values S are overwritten on D. A related subroutine, SLASDA, computes only the singular values, and optionally, the singular vectors in compact form.

## Arguments

N (input) INTEGER

: On entry, the row dimension of the upper bidiagonal matrix. This is also the dimension of the main diagonal array D.

SQRE (input) INTEGER
: Specifies the column dimension of the bidiagonal matrix. = 0: The bidiagonal matrix has column dimension M = N;  
  = 1: The bidiagonal matrix has column dimension M = N+1;

D (input/output) REAL array, dimension (N)
: On entry D contains the main diagonal of the bidiagonal matrix. On exit D, if INFO = 0, contains its singular values.

E (input) REAL array, dimension (M-1)
: Contains the subdiagonal entries of the bidiagonal matrix. On exit, E has been destroyed.

U (output) REAL array, dimension at least (LDQ, N)
: On exit, U contains the left singular vectors.

LDU (input) INTEGER
: On entry, leading dimension of U.

VT (output) REAL array, dimension at least (LDVT, M)
: On exit, VT' contains the right singular vectors.

LDVT (input) INTEGER
: On entry, leading dimension of VT. SMLSIZ (input) INTEGER On entry, maximum size of the subproblems at the bottom of the computation tree.

IWORK (workspace) INTEGER array, dimension (8*N)
WORK (workspace) REAL array, dimension (3*M**2+2*M)
INFO (output) INTEGER
: = 0: successful exit.  
  < 0: if INFO = -i, the i-th argument had an illegal value.  
  > 0: if INFO = 1, an singular value did not converge

## Further Details

Based on contributions by  
Ming Gu and Huan Ren, Computer Science Division, University of California at Berkeley, USA