---
title: dgbequb(l) - Linux man pagetemutemu
source: "https://linux.die.net/man/l/dgbequb"
---

# dgbequb(l) - Linux man page

## Name

DGBEQUB - computes row and column scalings intended to equilibrate an M-by-N matrix A and reduce its condition number

## Synopsis

SUBROUTINE DGBEQUB(

M, N, KL, KU, AB, LDAB, R, C, ROWCND, COLCND, AMAX, INFO )

IMPLICIT

NONE

INTEGER

INFO, KL, KU, LDAB, M, N

DOUBLE

PRECISION AMAX, COLCND, ROWCND

DOUBLE

PRECISION AB( LDAB, * ), C( * ), R( * )

## Purpose

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEJ8aFTX9DeYwdcsrzfgwnyU&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/algo_check/auto/99def3b6457b842f3e98773b733849cb_1748555345323.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/algo_check/auto/99def3b6457b842f3e98773b733849cb_1748555345323.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQmIegh_qArV_Xpyc2yuPVZopVH1cq_vm5sFKCQFwTmtBTlH74l9yedfFXF6lmMB95Mnc5u7EcVPkGCpULwrw7wApdlqA)

DGBEQUB computes row and column scalings intended to equilibrate an M-by-N matrix A and reduce its condition number. R returns the row scale factors and C the column scale factors, chosen to try to make the largest element in each row and column of the matrix B with elements B(i,j)= **R** (i)*A(i,j)* **C** (j) have an absolute value of at most the radix.  
**R** (i) and **C** (j) are restricted to be a power of the radix between SMLNUM = smallest safe number and BIGNUM = largest safe number. Use of these scaling factors is not guaranteed to reduce the condition number of A but works well in practice.  
This routine differs from DGEEQU by restricting the scaling factors to a power of the radix. Baring over- and underflow, scaling by these factors introduces no additional rounding errors. However, the scaled entries' magnitured are no longer approximately 1 but lie between sqrt(radix) and 1/sqrt(radix).

## Arguments

M (input) INTEGER

: The number of rows of the matrix A. M >= 0.

N (input) INTEGER
: The number of columns of the matrix A. N >= 0.

KL (input) INTEGER
: The number of subdiagonals within the band of A. KL >= 0.

KU (input) INTEGER
: The number of superdiagonals within the band of A. KU >= 0.

AB (input) DOUBLE PRECISION array, dimension (LDAB,N)
: On entry, the matrix A in band storage, in rows 1 to KL+KU+1. The j-th column of A is stored in the j-th column of the array AB as follows: AB(KU+1+i-j,j) = A(i,j) for max(1,j-KU)<=i<=min(N,j+kl)

LDAB (input) INTEGER
: The leading dimension of the array A. LDAB >= max(1,M).

R (output) DOUBLE PRECISION array, dimension (M)
: If INFO = 0 or INFO > M, R contains the row scale factors for A.

C (output) DOUBLE PRECISION array, dimension (N)
: If INFO = 0, C contains the column scale factors for A.

ROWCND (output) DOUBLE PRECISION
: If INFO = 0 or INFO > M, ROWCND contains the ratio of the smallest **R** (i) to the largest **R** (i). If ROWCND >= 0.1 and AMAX is neither too large nor too small, it is not worth scaling by R.

COLCND (output) DOUBLE PRECISION
: If INFO = 0, COLCND contains the ratio of the smallest **C** (i) to the largest **C** (i). If COLCND >= 0.1, it is not worth scaling by C.

AMAX (output) DOUBLE PRECISION
: Absolute value of largest matrix element. If AMAX is very close to overflow or very close to underflow, the matrix should be scaled.

INFO (output) INTEGER
: = 0: successful exit  
  < 0: if INFO = -i, the i-th argument had an illegal value  
  > 0: if INFO = i, and i is  
  <= M: the i-th row of A is exactly zero  
  > M: the (i-M)-th column of A is exactly zero

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEJ8aFTX9DeYwdcsrzfgwnyU&pixel=true) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRjAoaFAWZoLa7nzxfHtUWm9iTcfrgVIEBkr9ViPrP6bGYwsCQ8g6ZR5oJ3HWWe-xIwLLe4RJVi4pCTYhK2qFIqtJPVmA)