---
title: dlabrd(l) - Linux man pagetemu
source: "https://linux.die.net/man/l/dlabrd"
---

# dlabrd(l) - Linux man page

## Name

DLABRD - reduces the first NB rows and columns of a real general m by n matrix A to upper or lower bidiagonal form by an orthogonal transformation Q' * A * P, and returns the matrices X and Y which are needed to apply the transformation to the unreduced part of A

## Synopsis

SUBROUTINE DLABRD(

M, N, NB, A, LDA, D, E, TAUQ, TAUP, X, LDX, Y, LDY )

INTEGER

LDA, LDX, LDY, M, N, NB

DOUBLE

PRECISION A( LDA, * ), D( * ), E( * ), TAUP( * ), TAUQ( * ), X( LDX, * ), Y( LDY, * )

## Purpose

DLABRD reduces the first NB rows and columns of a real general m by n matrix A to upper or lower bidiagonal form by an orthogonal transformation Q' * A * P, and returns the matrices X and Y which are needed to apply the transformation to the unreduced part of A. If m >= n, A is reduced to upper bidiagonal form; if m < n, to lower bidiagonal form.  
This is an auxiliary routine called by DGEBRD

## Arguments

M (input) INTEGER

: The number of rows in the matrix A.

N (input) INTEGER
: The number of columns in the matrix A.

NB (input) INTEGER
: The number of leading rows and columns of A to be reduced.

A (input/output) DOUBLE PRECISION array, dimension (LDA,N)
: On entry, the m by n general matrix to be reduced. On exit, the first NB rows and columns of the matrix are overwritten; the rest of the array is unchanged. If m >= n, elements on and below the diagonal in the first NB columns, with the array TAUQ, represent the orthogonal matrix Q as a product of elementary reflectors; and elements above the diagonal in the first NB rows, with the array TAUP, represent the orthogonal matrix P as a product of elementary reflectors. If m < n, elements below the diagonal in the first NB columns, with the array TAUQ, represent the orthogonal matrix Q as a product of elementary reflectors, and elements on and above the diagonal in the first NB rows, with the array TAUP, represent the orthogonal matrix P as a product of elementary reflectors. See Further Details. LDA (input) INTEGER The leading dimension of the array A. LDA >= max(1,M).

D (output) DOUBLE PRECISION array, dimension (NB)
: The diagonal elements of the first NB rows and columns of the reduced matrix. **D** (i) = A(i,i).

E (output) DOUBLE PRECISION array, dimension (NB)
: The off-diagonal elements of the first NB rows and columns of the reduced matrix.

TAUQ (output) DOUBLE PRECISION array dimension (NB)
: The scalar factors of the elementary reflectors which represent the orthogonal matrix Q. See Further Details. TAUP (output) DOUBLE PRECISION array, dimension (NB) The scalar factors of the elementary reflectors which represent the orthogonal matrix P. See Further Details. X (output) DOUBLE PRECISION array, dimension (LDX,NB) The m-by-nb matrix X required to update the unreduced part of A.

LDX (input) INTEGER
: The leading dimension of the array X. LDX >= M.

Y (output) DOUBLE PRECISION array, dimension (LDY,NB)
: The n-by-nb matrix Y required to update the unreduced part of A.

LDY (input) INTEGER
: The leading dimension of the array Y. LDY >= N.

## Further Details

The matrices Q and P are represented as products of elementary reflectors:  
Q = **H** (1) **H** (2) . . . H(nb) and P = **G** (1) **G** (2) . . . G(nb) Each **H** (i) and **G** (i) has the form:  
**H** (i) = I - tauq * v * v' and **G** (i) = I - taup * u * u' where tauq and taup are real scalars, and v and u are real vectors. If m >= n, v(1:i-1) = 0, **v** (i) = 1, and v(i:m) is stored on exit in A(i:m,i); u(1:i) = 0, u(i+1) = 1, and u(i+1:n) is stored on exit in A(i,i+1:n); tauq is stored in **TAUQ** (i) and taup in **TAUP** (i). If m < n, v(1:i) = 0, v(i+1) = 1, and v(i+1:m) is stored on exit in A(i+2:m,i); u(1:i-1) = 0, **u** (i) = 1, and u(i:n) is stored on exit in A(i,i+1:n); tauq is stored in **TAUQ** (i) and taup in **TAUP** (i). The elements of the vectors v and u together form the m-by-nb matrix V and the nb-by-n matrix U' which are needed, with X and Y, to apply the transformation to the unreduced part of the matrix, using a block update of the form: A := A - V*Y' - X*U'.  
The contents of A on exit are illustrated by the following examples with nb = 2:  
m = 6 and n = 5 (m > n): m = 5 and n = 6 (m < n): ( 1 1 u1 u1 u1 ) ( 1 u1 u1 u1 u1 u1 ) ( v1 1 1 u2 u2 ) ( 1 1 u2 u2 u2 u2 ) ( v1 v2 a a a ) ( v1 1 a a a a ) ( v1 v2 a a a ) ( v1 v2 a a a a ) ( v1 v2 a a a ) ( v1 v2 a a a a ) ( v1 v2 a a a )  
where a denotes an element of the original matrix which is unchanged, vi denotes an element of the vector defining **H** (i), and ui an element of the vector defining **G** (i).

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEI5QYu3fzCyu69RIfttzptA&pixel=true) ![https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-goods-image-g/2013f770000/64f697ea-80b9-44a4-a02c-5e846cb699b4_5184x5184.jpeg.format.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-goods-image-g/2013f770000/64f697ea-80b9-44a4-a02c-5e846cb699b4_5184x5184.jpeg.format.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-goods-image-g/2013f776f78/77e96b43-57cf-43de-a5ac-05a26638da18_5184x5184.jpeg.format.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-goods-image-g/2013f776f78/77e96b43-57cf-43de-a5ac-05a26638da18_5184x5184.jpeg.format.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRSQYFDCVh6WWsDaUS6cU6etZ5cTlC2WNgI1g8j6rae2JxudlKSR1GXWFqqtxhodyE5pt0ZZaZyR1IkxGe6rOT7ovNVpg)