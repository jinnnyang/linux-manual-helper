---
title: zbdsqr(l) - Linux man page
source: "https://linux.die.net/man/l/zbdsqr"
---

# zbdsqr(l) - Linux man page

## Name

ZBDSQR - computes the singular values and, optionally, the right and/or left singular vectors from the singular value decomposition (SVD) of a real N-by-N (upper or lower) bidiagonal matrix B using the implicit zero-shift QR algorithm

## Synopsis

SUBROUTINE ZBDSQR(

UPLO, N, NCVT, NRU, NCC, D, E, VT, LDVT, U, LDU, C, LDC, RWORK, INFO )

CHARACTER

UPLO

INTEGER

INFO, LDC, LDU, LDVT, N, NCC, NCVT, NRU

DOUBLE

PRECISION D( * ), E( * ), RWORK( * )

COMPLEX*16

C( LDC, * ), U( LDU, * ), VT( LDVT, * )

## Purpose

ZBDSQR computes the singular values and, optionally, the right and/or left singular vectors from the singular value decomposition (SVD) of a real N-by-N (upper or lower) bidiagonal matrix B using the implicit zero-shift QR algorithm. The SVD of B has the form B = Q * S * P**H  
where S is the diagonal matrix of singular values, Q is an orthogonal matrix of left singular vectors, and P is an orthogonal matrix of right singular vectors. If left singular vectors are requested, this subroutine actually returns U*Q instead of Q, and, if right singular vectors are requested, this subroutine returns P**H*VT instead of P**H, for given complex input matrices U and VT. When U and VT are the unitary matrices that reduce a general matrix A to bidiagonal form: A = U*B*VT, as computed by ZGEBRD, then  
A = (U*Q) * S * (P**H*VT)  
is the SVD of A. Optionally, the subroutine may also compute Q**H*C for a given complex input matrix C.  
See "Computing Small Singular Values of Bidiagonal Matrices With Guaranteed High Relative Accuracy," by J. Demmel and W. Kahan, LAPACK Working Note #3 (or SIAM J. Sci. Statist. Comput. vol. 11, no. 5, pp. 873-912, Sept 1990) and  
"Accurate singular values and differential qd algorithms," by B. Parlett and V. Fernando, Technical Report CPAM-554, Mathematics Department, University of California at Berkeley, July 1992 for a detailed description of the algorithm.

## Arguments

UPLO (input) CHARACTER*1

: = 'U': B is upper bidiagonal;  
  = 'L': B is lower bidiagonal.

N (input) INTEGER
: The order of the matrix B. N >= 0.

NCVT (input) INTEGER
: The number of columns of the matrix VT. NCVT >= 0.

NRU (input) INTEGER
: The number of rows of the matrix U. NRU >= 0.

NCC (input) INTEGER
: The number of columns of the matrix C. NCC >= 0.

D (input/output) DOUBLE PRECISION array, dimension (N)
: On entry, the n diagonal elements of the bidiagonal matrix B. On exit, if INFO=0, the singular values of B in decreasing order.

E (input/output) DOUBLE PRECISION array, dimension (N-1)
: On entry, the N-1 offdiagonal elements of the bidiagonal matrix B. On exit, if INFO = 0, E is destroyed; if INFO > 0, D and E will contain the diagonal and superdiagonal elements of a bidiagonal matrix orthogonally equivalent to the one given as input.

VT (input/output) COMPLEX*16 array, dimension (LDVT, NCVT)
: On entry, an N-by-NCVT matrix VT. On exit, VT is overwritten by P**H * VT. Not referenced if NCVT = 0.

LDVT (input) INTEGER
: The leading dimension of the array VT. LDVT >= max(1,N) if NCVT > 0; LDVT >= 1 if NCVT = 0.

U (input/output) COMPLEX*16 array, dimension (LDU, N)
: On entry, an NRU-by-N matrix U. On exit, U is overwritten by U * Q. Not referenced if NRU = 0.

LDU (input) INTEGER
: The leading dimension of the array U. LDU >= max(1,NRU).

C (input/output) COMPLEX*16 array, dimension (LDC, NCC)
: On entry, an N-by-NCC matrix C. On exit, C is overwritten by Q**H * C. Not referenced if NCC = 0.

LDC (input) INTEGER
: The leading dimension of the array C. LDC >= max(1,N) if NCC > 0; LDC >=1 if NCC = 0.

RWORK (workspace) DOUBLE PRECISION array, dimension (2*N)
: if NCVT = NRU = NCC = 0, (max(1, 4*N-4)) otherwise

INFO (output) INTEGER
: = 0: successful exit  
  < 0: If INFO = -i, the i-th argument had an illegal value  
  > 0: the algorithm did not converge; D and E contain the elements of a bidiagonal matrix which is orthogonally similar to the input matrix B; if INFO = i, i elements of E have not converged to zero.

## Parameters

TOLMUL DOUBLE PRECISION, default = max(10,min(100,EPS**(-1/8)))

: TOLMUL controls the convergence criterion of the QR loop. If it is positive, TOLMUL*EPS is the desired relative precision in the computed singular values. If it is negative, abs(TOLMUL*EPS*sigma_max) is the desired absolute accuracy in the computed singular values (corresponds to relative accuracy abs(TOLMUL*EPS) in the largest singular value. abs(TOLMUL) should be between 1 and 1/EPS, and preferably between 10 (for fast convergence) and .1/EPS (for there to be some accuracy in the results). Default is to lose at either one eighth or 2 of the available decimal digits in each computed singular value (whichever is smaller).

MAXITR INTEGER, default = 6
: MAXITR controls the maximum number of passes of the algorithm through its inner loop. The algorithms stops (and so fails to converge) if the number of passes through the inner loop exceeds MAXITR*N**2.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVPR_123aWPS8vg8FUR-MLy0Xq4lf0w8ScgSHUZrbVCoBocXJqI8SvrI_Dd_lCdTlMldOnzxWRHt1iOyvSWrqER14LZvPJOGvJ8DiujmKA8xG-twg936Q0rYXKY0dXIz5696bf3Cbhu0IlR3-6fUGMESnWGweimDQTXmEY9pGZD7lfDF_Cx_KSU9LrFn0NhywwK1ozl1uMuLibZ8pwiN7fup9Z9V5zJ2CRJ6meQW-HLasF7SeDP9V13ASa3qQ-QigStHWCyZaCNfQYmk95BHOPYQyt8MguLvUi3JBWycdTVPG-y8CzzNb0DKOzMg9C8rdpO0pyXI7n1FNuxaWSHaMTUEJH8Lfs4s0ktMRXvuEkJkt-i9vXORN4TTbq7BHaUHQ2o2-HedFP0g4iXP_GPRlYKeWv55Sf2QUPAAe1Ah4B4s_Oqm3ajIWhISV4LgUHlh2Rwr9y9vsgoqRBBdeHSLXXyxo1DZusYufFb1U0325owvI13GTYN3qWUZ5xh90sYG1g_G30n_mF2adTrPiX3yBfc9cn-5oNFrGQSKwdtMFGQmPVaAJyviyzZqorzfMJW-9Jaf9VGuXGv3hY1TkDAjoofNe4v-2Ipe3BKWkjj4vOwmsyfxMgZsd_sMiLKmmDT6taC62J-QlCDPOJZc-ocnpT1Wlm8AGiHYtwKKXjlgnMyJxof9gQHaAoA8Qal3O8H04D4zbDk2KYNA_EHmPcYc_YU7fXpJ08nBmOr_yiivsgx1KHbc_ENHJ0zO9owL8ou-I_M4eGGxE6SLK50YxUEjV9mGwnZMpzU4Gb75bNmocKtOSW_0OUpB8XKPA4cxvCvgOvicBhvsLSQ4rYd1I8y4ESILfTk6TNXOpRbAc85v167nQwYrwn535rgbGvD4vPoQuqWN4uQ2V4GZ44u1zEpg2BAe-HBYipAq7K7RumbMJJQyKU9LPMLGuBOjSRfwNTl0V5J8o25qhs-LAQAd-GuZrGIJ_yH8ShRB-jnJdVew-0NTHTdjhhbpXJWH0yd1KCPy6Ay7_y34RFSCtzW52fMC8KfpC7IfYjjfS89DjIVaqQmA3deMv0e2-I3YlZJ6NEqtlZI-aEJWJwDEqcsdU4X7BYZa-D6n5wDscrBlOO765dTYMOKUtMEITwsFSZ6kjWdAOq_y8QqpC6AioaQgR2Qe0SkU4K_y_tzOM2uumtPY8H0LlQ9xXPwZo0Ku1QhgyQ0NUglueFTyyRFpL9OC1kIM3NYPQTvgTv31pdVEPnzP_pDBdEHu8OfC6MsTk8Zi6uHnX5tRb5K1iZzKkK3mKkk63ruXLHweYqYpm9u27dPvkohniCOMS3rHV3OJyBj9mZmIuioruIlsYnMdNs7o-5w7d7MOrj-Mdl9qGan4oKCHtKcR0_i54Dqzsc5V8OM2WS_MSBPhuQ0EqILTNc480sEJ6-VfheTRhMkuiXtYGk74_uNvbWWVqmpYxnviFluytAqJfjhLQYf_MRTNETc0LLUDXY0iW7wAldhuTsJy2FqSNA0mNxUKu1bT1i9dGSMA9d5iWv9CIm0N1z_yfDLIIsXl_1OEBCz_QBLHISr7HcKkkCXOHPcn-fEsaAgOPrYt5z6qeiT5882WUJ32yMrb6wEMshRZdXf1RywzURMG2nmeFaY2HWNSh9nw2GIAkFPf94Z8MSTzSH7BGw_ONdro1A3BbcLup4qgA7ytZ7mkNuWLzyd7Cz2EQ__M-MlzKovKrKf417JQXcQjF3el-b_WVZMK3fFOnHmeyeg1s0thJMvkUdwu1LhVTknp1jQRqCp6Yhqcq4720RiYArHXagJivj5SnlAeUux484JCSrWycM8-ntXKCLwtxfgKWoqHWvpM840964pA21m8Wty-Xz_23QT_Zq0cz6wwLcRSf4Ur2W_0T92uuqb4Poq7E35mlZeynjCZodssOYlBvr563hhqRf8O5EoYPm-LDbKageOafT5Cfto015WHlKpDMFmjRvulDCyUyOaWq6O1hfqYGIfysre9EJ_TkTRD-xIUtldpzmGSFWZ5wOaewJhWRSqTHmGuzGYnEcI4lf7qWD3kPd8ICDIj2aYGJXwI7ttLmchUYdx5er2k87dcqLl7sHNU-V2XVzdmVbYBnAfYHpUxfg1--Uiz5tacbJA8C8iRFqSr7h-Nm_YlEd4AIZoRJvrfu3EjBsQGanD230FsGgPV50PPvB-POrZuuEaZbfNZKXay6dBx8meU4aFEr7vvctf_cuW2NJRMRfxdxs72BSj4M7UY33UQcdZAY9teY8kkNhVI3B02fKyzy545Ni014Yq-z-Yr2npbdL4DyhbgLhC47sVrDHgd_tsrV9j45_8be4gumGWB27Qh211iSfJR1W44sAjkn0tgK_Lm-69s2M6PM1JA-mwtu1gbSTuDA7jP-WncvXLeUL_9cAYcN_NNTbaOk3dZkZKi1CEVLIbq5n1YkyYoe7vsEB5QBOSeuO-V2x9ivTyS-pM2NZN4W3PT56deZjVqQ&opi=122715837)Learn moreReplayLearn more