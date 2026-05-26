---
title: sgelss(l) - Linux man page
source: "https://linux.die.net/man/l/sgelss"
---

# sgelss(l) - Linux man page

## Name

SGELSS - computes the minimum norm solution to a real linear least squares problem

## Synopsis

SUBROUTINE SGELSS(

M, N, NRHS, A, LDA, B, LDB, S, RCOND, RANK, WORK, LWORK, INFO )

INTEGER

INFO, LDA, LDB, LWORK, M, N, NRHS, RANK

REAL

RCOND

REAL

A( LDA, * ), B( LDB, * ), S( * ), WORK( * )

## Purpose

SGELSS computes the minimum norm solution to a real linear least squares problem: Minimize 2-norm(| b - A*x |).  
using the singular value decomposition (SVD) of A. A is an M-by-N matrix which may be rank-deficient.  
Several right hand side vectors b and solution vectors x can be handled in a single call; they are stored as the columns of the M-by-NRHS right hand side matrix B and the N-by-NRHS solution matrix X.  
The effective rank of A is determined by treating as zero those singular values which are less than RCOND times the largest singular value.

## Arguments

M (input) INTEGER

: The number of rows of the matrix A. M >= 0.

N (input) INTEGER
: The number of columns of the matrix A. N >= 0.

NRHS (input) INTEGER
: The number of right hand sides, i.e., the number of columns of the matrices B and X. NRHS >= 0.

A (input/output) REAL array, dimension (LDA,N)
: On entry, the M-by-N matrix A. On exit, the first min(m,n) rows of A are overwritten with its right singular vectors, stored rowwise.

LDA (input) INTEGER
: The leading dimension of the array A. LDA >= max(1,M).

B (input/output) REAL array, dimension (LDB,NRHS)
: On entry, the M-by-NRHS right hand side matrix B. On exit, B is overwritten by the N-by-NRHS solution matrix X. If m >= n and RANK = n, the residual sum-of-squares for the solution in the i-th column is given by the sum of squares of elements n+1:m in that column.

LDB (input) INTEGER
: The leading dimension of the array B. LDB >= max(1,max(M,N)).

S (output) REAL array, dimension (min(M,N))
: The singular values of A in decreasing order. The condition number of A in the 2-norm = **S** (1)/S(min(m,n)).

RCOND (input) REAL
: RCOND is used to determine the effective rank of A. Singular values **S** (i) <= RCOND* **S** (1) are treated as zero. If RCOND < 0, machine precision is used instead.

RANK (output) INTEGER
: The effective rank of A, i.e., the number of singular values which are greater than RCOND* **S** (1).

WORK (workspace/output) REAL array, dimension (MAX(1,LWORK))
: On exit, if INFO = 0, **WORK** (1) returns the optimal LWORK.

LWORK (input) INTEGER
: The dimension of the array WORK. LWORK >= 1, and also: LWORK >= 3*min(M,N) + max( 2*min(M,N), max(M,N), NRHS ) For good performance, LWORK should generally be larger. If LWORK = -1, then a workspace query is assumed; the routine only calculates the optimal size of the WORK array, returns this value as the first entry of the WORK array, and no error message related to LWORK is issued by XERBLA.

INFO (output) INTEGER
: = 0: successful exit  
  < 0: if INFO = -i, the i-th argument had an illegal value.  
  > 0: the algorithm for computing the SVD failed to converge; if INFO = i, i off-diagonal elements of an intermediate bidiagonal form did not converge to zero.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVod8J53TSRm28nEPhMiXrOc9-6XP3CKi2sw2Vy5xbIqXV-NwMejVJ1iKjxRxbiQ3NdAuL93AISrSUcg7nvPkdpj3DFsHYstFdDzs2Gf5IMAnpEPmxq8gp3t8vQVSPxMjtYOIPwisYjpRDul_abxmUq0L-vlI0zNjbx_utUfDW0fzKrIC1nggh4fOQIYRJXSNIY3TJa74XqMKsbDZMIwTJc_bTRjoJVRQnNINzUL0RUs1xgRC37_IJnVbX9TYd28TNrRu6UD6nWCJQg2Kc0z2Jke1mnBWMkUZTPKoZcvAwUJpdSLYsf9APiibAdkskg09GHPctJNMUzBdBPngG37OT-NDZcz7qNusaDAt6jdOC8xUmV-tIPDWl_d7Tr9U9jia-ooyDequC8kpE_XuKVx37hPIQLDjWEMRn85aNptahjz31Ue2nxKha39h8Jqs3-Q_pTCh0lrxKKULnMkSQRdDu_dNxMdFQZF02jzecVDH1xJODANgMYFjKIIhYHVDgOXCyQSckZG3Ii2H6Fym3fkOY0cjWFXM6rvpttDBobNJFCotxbfg4m-Mq2W1tYM8wMa0Tz_VEPrXs2DJgbPUjpDKD7WAj1HFOCE_0No3Gjx6fADCKYt_aHlUko7h08BtcdwdLSOwQKPKb6nOCiFDwdaqYm2f8ODg_egj8ubKd0PexSJL1uYOIg6cA2-sH0KoorZ4VQiQuM2culi_qq9mM-vBU_3gbYCmneCGAF6xFhrwpnMGpsgFkuaf6CKk4_CwJN9hVYj2PWOqjHSxAaM0do7_y-vyTwvQNFzrphOjwTnHVCtxz-FJviFMKJah1ETNyEDyFD8PSc4he5O9kTLUQIGHTV_d8BAqbt0si2Kuqal2LYFvwORZ5H1-qoxCp46r-FZ7YMCihsv580MiNdu54gwbU5eqHDIkmORPDXpo198zYeoZwCTpogaYNRToLHOuIxntnUTKLUYDQri6v9ZRZ94gl8pTXLfuFakPlMxCvtgE3B-gfWqz3sF1UFv4tpQTJ3JomxjK3MtsW529MJRYXSDMyQfKJ6bCFmJgmN2MjpBNQ4FVnOveRa2ivmQKuFfBCoSd2LfxUArBfGom2vA0-wIGSACPfIcChfaTfoKTjJLF_Jc_KqIKbML6RyauQQl9bu5MDwojsiySvHWhDfvuSzb8hrEHL9DsnM3hRE_TM8DFoSYviD26lzYSgE3u5paRP8lM8DRm-0nk43l258MEjPIqXVzzVCdGEcMa5Q2LV73kiYnVrwAQM-Zly2EDW76t2IVEudWXj9wllvVyS_lgQ90G6fmwyRwYgGfW59uehsWZYHPZcmHii8_UJdPblIcIbVNIQn6OsoCfIXuKED02xBX-RfQZWAobmJSvj2XoKnS_W8ELK_mj6HJAKzMm9Pj9JV-kg84YV-13EnX2i4bAywBBJgT3IZpT9vDymSMrsq47Uc59h0Y4JWW4ekBUrfizyYz_eTyZeLUy-i47qSYlMM0icIZmvDkTY0AcmPgJEnofZDZeZcVwiMl7juCO_U5-eByg1md_A6rgMBh1mC0r9kjCAW2BF1tR5BeCsoQdwWvKZlQuthD5OU9ODU2M2VU7BUmXnGyCl4rDqvAIq0vZQZMaDYEGHhA78M2dncrblfbEukh4colellRwYxWK4ZZZCJXvSyrjrAtumPMWloVvlqohkUu0y49M0BqotFMJ8mEdjs4GMXQrYJGNAl3FJHxNJhm0jXR0u5CWeo43gOXbwv_SRQ2wTqHmCCxG9Odnw2bX7yeNzvtPEYgaaMjUcsJnxa20LuTUMyQIpHGmgiZGoAwP1Ur3CRK414FnYYMTOxgd_v6uuZF7jZpR9HgTpKNrRREFvsNZuLE_tbqrPCwdTk6lyd1ZUlFKYMSTsDKokjcln1j-nzDPMaq8y--B9v_R9Aq-AoCLqWooDlOrAypHWPdSKGmGfhhmjneILiBldzMgjFwgiie_163Vn6rx-AwBYCnUizq5QNFuPnamxidsKpKufoPSwjwn7TImIdfyaovbYOwVi0_Pc55MPex1RH4ipDgEvtD-EqMnX94FV-dmRzHcrh9MexG2H-XeH7XXh814Lr9vF-CmAfhgzc6sC7-xqYswV0ZNHdFnuNx0y74nasOsSAshacLsXHE4vHrQpOwz5sjymyrIXagwPMeTPAMKm7OHvs1KiwTX2R_w3ZoIzJHfdxAqWW5vgZm5PpqderrmUZa7CDScdCpeu-Hdam4Ix9Z_agZJFY0uNfdtpzxi28wgZTJHngNnLyj48JwmmWfCQtwuYjYZLW2kTP3mUD_W30Bt1HgeY2fLMCC2jmbu-jyooSzz9x4n11iH1LsGs0Ont8uPjAttzeSvvt7pMqlKlaK23Eo8mFMxDto-A2TLRvkeOhAQKex4RwKOobidkTHILcUWKNB3-p5i4HTW85WgiLyBV3Ro-kfcyvslRMkhDqhCs28bQmqNuYAjfS1vXINoEvnmhKmYdf92pfEkDn7wg&opi=122715837)Learn moreReplayLearn more