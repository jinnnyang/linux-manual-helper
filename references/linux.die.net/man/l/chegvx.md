---
title: chegvx(l) - Linux man page
source: "https://linux.die.net/man/l/chegvx"
---

# chegvx(l) - Linux man page

## Name

CHEGVX - computes selected eigenvalues, and optionally, eigenvectors of a complex generalized Hermitian-definite eigenproblem, of the form A*x=(lambda)*B*x, A*Bx=(lambda)*x, or B*A*x=(lambda)*x

## Synopsis

SUBROUTINE CHEGVX(

ITYPE, JOBZ, RANGE, UPLO, N, A, LDA, B, LDB, VL, VU, IL, IU, ABSTOL, M, W, Z, LDZ, WORK, LWORK, RWORK, IWORK, IFAIL, INFO )

CHARACTER

JOBZ, RANGE, UPLO

INTEGER

IL, INFO, ITYPE, IU, LDA, LDB, LDZ, LWORK, M, N

REAL

ABSTOL, VL, VU

INTEGER

IFAIL( * ), IWORK( * )

REAL

RWORK( * ), W( * )

COMPLEX

A( LDA, * ), B( LDB, * ), WORK( * ), Z( LDZ, * )

## Purpose

CHEGVX computes selected eigenvalues, and optionally, eigenvectors of a complex generalized Hermitian-definite eigenproblem, of the form A*x=(lambda)*B*x, A*Bx=(lambda)*x, or B*A*x=(lambda)*x. Here A and B are assumed to be Hermitian and B is also positive definite. Eigenvalues and eigenvectors can be selected by specifying either a range of values or a range of indices for the desired eigenvalues.

## Arguments

ITYPE (input) INTEGER

: Specifies the problem type to be solved:  
  = 1: A*x = (lambda)*B*x  
  = 2: A*B*x = (lambda)*x  
  = 3: B*A*x = (lambda)*x

JOBZ (input) CHARACTER*1
: = 'N': Compute eigenvalues only;  
  = 'V': Compute eigenvalues and eigenvectors.

RANGE (input) CHARACTER*1
: = 'A': all eigenvalues will be found.  
  = 'V': all eigenvalues in the half-open interval (VL,VU] will be found. = 'I': the IL-th through IU-th eigenvalues will be found.

UPLO (input) CHARACTER*1
: = 'U': Upper triangles of A and B are stored;  
  = 'L': Lower triangles of A and B are stored.

N (input) INTEGER
: The order of the matrices A and B. N >= 0.

A (input/output) COMPLEX array, dimension (LDA, N)
: On entry, the Hermitian matrix A. If UPLO = 'U', the leading N-by-N upper triangular part of A contains the upper triangular part of the matrix A. If UPLO = 'L', the leading N-by-N lower triangular part of A contains the lower triangular part of the matrix A. On exit, the lower triangle (if UPLO='L') or the upper triangle (if UPLO='U') of A, including the diagonal, is destroyed.

LDA (input) INTEGER
: The leading dimension of the array A. LDA >= max(1,N).

B (input/output) COMPLEX array, dimension (LDB, N)
: On entry, the Hermitian matrix B. If UPLO = 'U', the leading N-by-N upper triangular part of B contains the upper triangular part of the matrix B. If UPLO = 'L', the leading N-by-N lower triangular part of B contains the lower triangular part of the matrix B. On exit, if INFO <= N, the part of B containing the matrix is overwritten by the triangular factor U or L from the Cholesky factorization B = U**H*U or B = L*L**H.

LDB (input) INTEGER
: The leading dimension of the array B. LDB >= max(1,N).

VL (input) REAL
: VU (input) REAL If RANGE='V', the lower and upper bounds of the interval to be searched for eigenvalues. VL < VU. Not referenced if RANGE = 'A' or 'I'.

IL (input) INTEGER
: IU (input) INTEGER If RANGE='I', the indices (in ascending order) of the smallest and largest eigenvalues to be returned. 1 <= IL <= IU <= N, if N > 0; IL = 1 and IU = 0 if N = 0. Not referenced if RANGE = 'A' or 'V'.

ABSTOL (input) REAL
: The absolute error tolerance for the eigenvalues. An approximate eigenvalue is accepted as converged when it is determined to lie in an interval [a,b] of width less than or equal to ABSTOL + EPS * max( |a|,|b| ) , where EPS is the machine precision. If ABSTOL is less than or equal to zero, then EPS*|T| will be used in its place, where |T| is the 1-norm of the tridiagonal matrix obtained by reducing A to tridiagonal form. Eigenvalues will be computed most accurately when ABSTOL is set to twice the underflow threshold 2*SLAMCH('S'), not zero. If this routine returns with INFO>0, indicating that some eigenvectors did not converge, try setting ABSTOL to 2*SLAMCH('S').

M (output) INTEGER
: The total number of eigenvalues found. 0 <= M <= N. If RANGE = 'A', M = N, and if RANGE = 'I', M = IU-IL+1.

W (output) REAL array, dimension (N)
: The first M elements contain the selected eigenvalues in ascending order.

Z (output) COMPLEX array, dimension (LDZ, max(1,M))
: If JOBZ = 'N', then Z is not referenced. If JOBZ = 'V', then if INFO = 0, the first M columns of Z contain the orthonormal eigenvectors of the matrix A corresponding to the selected eigenvalues, with the i-th column of Z holding the eigenvector associated with **W** (i). The eigenvectors are normalized as follows: if ITYPE = 1 or 2, Z**T*B*Z = I; if ITYPE = 3, Z**T* **inv** (B)*Z = I. If an eigenvector fails to converge, then that column of Z contains the latest approximation to the eigenvector, and the index of the eigenvector is returned in IFAIL. Note: the user must ensure that at least max(1,M) columns are supplied in the array Z; if RANGE = 'V', the exact value of M is not known in advance and an upper bound must be used.

LDZ (input) INTEGER
: The leading dimension of the array Z. LDZ >= 1, and if JOBZ = 'V', LDZ >= max(1,N).

WORK (workspace/output) COMPLEX array, dimension (MAX(1,LWORK))
: On exit, if INFO = 0, **WORK** (1) returns the optimal LWORK.

LWORK (input) INTEGER
: The length of the array WORK. LWORK >= max(1,2*N). For optimal efficiency, LWORK >= (NB+1)*N, where NB is the blocksize for CHETRD returned by ILAENV. If LWORK = -1, then a workspace query is assumed; the routine only calculates the optimal size of the WORK array, returns this value as the first entry of the WORK array, and no error message related to LWORK is issued by XERBLA.

RWORK (workspace) REAL array, dimension (7*N)
IWORK (workspace) INTEGER array, dimension (5*N)
IFAIL (output) INTEGER array, dimension (N)
: If JOBZ = 'V', then if INFO = 0, the first M elements of IFAIL are zero. If INFO > 0, then IFAIL contains the indices of the eigenvectors that failed to converge. If JOBZ = 'N', then IFAIL is not referenced.

INFO (output) INTEGER
: = 0: successful exit  
  < 0: if INFO = -i, the i-th argument had an illegal value  
  > 0: CPOTRF or CHEEVX returned an error code:  
  <= N: if INFO = i, CHEEVX failed to converge; i eigenvectors failed to converge. Their indices are stored in array IFAIL. > N: if INFO = N + i, for 1 <= i <= N, then the leading minor of order i of B is not positive definite. The factorization of B could not be completed and no eigenvalues or eigenvectors were computed.

## Further Details

Based on contributions by  
Mark Fahey, Department of Mathematics, Univ. of Kentucky, USA

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWQxQblT5Lcg_tKeMbcwaScb9Z0UnAINwjGHbKh7qTuywIQN0JQhqsgQHcClQZTY5lMNGbL2ghKSVQmpvcm15rxthVfg84jYeFJtvTwGtIRGUeGUjIE79p8mquau-yWzA2Y9RZk1CDyGiO-mHnCy3mzTfD5HhSr291zNHcXcgUh5AwjgHgvDGksl1IsB3ij6phERslA2sHnHhTg6SrDWfAYStsuQr-Y0AfPqH6UMKSbVvBgmYRTr5bxoTtMYlrF5XzhHSpCLcz3aZtcydLif0jldsfNw8qM8hC7ZCuz1zGSNB2K1pyyLeEdwnfXvOfHcE8AtyiP8xiXuWztHg4roHStGkUCy6zy4zHc4V721AajBA_RkpPQq_4CrkWy8SsLXWnI6GspBZbB6ueoQoz-kFFWmDBMjEYVATmoqwrkNWhtyX85w5BqWKzwUhFpnaUXFI-qgnNfMhTYZJL9us9OSjWHUTRsfKYBK_7jOlsiXMuoJXkNUSZ__rT72K-pP-_LomjLpSOwd_CTcfV8qva27jp3Q-r--O8SBYMXSA22VIozpCR8wDGmNxp_jYkU2cCecaQS3V1dVWfqke9YjwUGmI7EeEctokuv38PdzYplQsSx6icPka88jxadkb7AsRkn_r-mHTV5EPE2vRryd2QJf0F1e2MNuMg4rBYVKVKPkhO0qhjMCawwZpu8EG7reEu0beZsLJqOUg_Swx_9M3wdSe5wuNBitFm6aFhA7gkoHmpdkHzX51C13D5yR9N4i-dOr2SaMpIfdAVSxBihQznsr24bOmBICBpRaHIAKMusPGjeEHEiplyFAmDmGU-yKvgUcHkCMh5mEihrvem1r_2fQ1K_p7-dA-p2PIwEC68ankBN49gi8BDPFkNtkKf-FrthAv7X7j_5KFFgM74zcT3P-p7NLXmXRXC1joBD9oHJMk8XZAfaXPWuJMznJs6hpRwWENCCXkSh4da2mm1-8KoflQP79XslIrvEsL9jTXUr3VDbxpooYGZ-_OpKc2-GO-kJRWBKlhM42CLTliObwcCGnYouzcZ5lCWupCSMWD2eJfZDh_Ipy1FYMavH4NXh5R1106Cv2QL6WfgvwqzM9yjbrwF5ctMLPUQL5njifB-oefFX8zv4zW7i-rzHpxCKSTUxkhpeJT53QvuSE4NL0tljsyc4rCFLyi9YSEfSK592ZgTHsNh1kLyg4Ro8y4S__t3fbB9sMt0AWmXZTTyA9AobRdazwqYeiNywahxOutmRvUeahveMw3QRK59LTBkEgrMVGQC9Mdr2-Z8iQ73MSYi6CxspEH7hAwTPssjHfKXkkWR8S_46F0Q-JG26gJkbc9CEyJo8-q6AQbtPAFH1FN8mcDAgN5EQfLpfjz1HkTLtvAV6dE_uYQs8_av4h69NsY-MbGq6vrI33hE6cbiiDazpzZC34g4pYhkzICAkapPpSQO_G2B-IdPjQAM-1B0q9oheT2535DVS_DvsTyPvzx5K4NF02HkgaH39PtFHGgx-UinSvHQ3ApKTDjcr7h2gfa8LfOTuBWjCXsdFwBRVgB7ohCv0S3E-F-0YA9XY-29-zL8cDSSmVSB7p-J7Wldade9T__SVleqJQs9sLf08fu8Xg1ChhL7YfcYidUXHaNrU9utwFyXOTg8yyKGVBkIaE5U7yPbMfuJ3eq5JQGISi1dt2xoDg_8kvZUQe7JkR3fNs4jOV7WyGyVwj5pV56AvL43-dmLrV0Wn7zRVNvcSjvSkq8NyItdPtiFrLsNoGk5i4YhCnqw-a87wahmd7eYg5IVlYhIO1Hjz--pLgAx8xVruCqJyx39HkNJbW2c5pji2HdXCdaOFLthJM-e6BjuLZCbLNWjtxjW8COWCIiUAd_DrPLOSgpl35FcTp06mzQ38RSKuHlKMD1S524qLmpWfqjSzwZUTlflR1JExJ7rvRSoypPj_4GL--bBcEE5S5xuANOAlANRJ2olbib2FLsdpv092In4aduLmEh7JXk-jYnDh_uW-Ww7GLw9Bjkt0lULhj_e1WYehxg5FoOmiJ8chpBU6o24jXdjw1dY0yDBFXEK1yZ0JB2GaMHUNKa5PhlNkLMfQhs2yX1rEhgOVEA37suieoTy6ue2xMSbUUbb6iKSxjfY2m7wXpXMeSxpxHA7ATT1ts74OO3TUjmJSebbzMuP8KYO7uq6YvokhpLRwEo0eLPLup7ld9OvI79ebo3wMkJ4G189zpUczjWotgZ23vkN2vZq4pJWcO-6cyRYxpaHGtgnwnj0-BjLxQN5hlVLvYnP79liMdo96oPGrTGK10ZCa3o-1cN3IRf9zBD4It5lYWD1Ta7WIC-GTCApwE54FKnYKb5HSbLjdh65-5rBeCliBng18w9DSrdswFpyhc1SSka-MSll8H9BsEBAUKZ_6HKcqVNR_kVlUsPYpeRl5KjoHe2N_2WFDfu3ZG8aYbQ2cCf7aUN-506j3YjuSIqv7aZNV6iGHbp-11f7COsrVFp4mTgCg0IdGzKOI3DB3x8Gw2aExT11HWmANRtSDnBpUIN552CIOrrUkZNXv2zVHX2VeddRNgiRXTCR-JJYdZx2QGu0sipPw_jw_qpQYw0SJDi4SVXRS9YoBxGMyYeBbnRq7&opi=122715837)Learn moreReplayLearn more