---
title: zgttrf(l) - Linux man page
source: "https://linux.die.net/man/l/zgttrf"
---

# zgttrf(l) - Linux man page

## Name

ZGTTRF - computes an LU factorization of a complex tridiagonal matrix A using elimination with partial pivoting and row interchanges

## Synopsis

SUBROUTINE ZGTTRF(

N, DL, D, DU, DU2, IPIV, INFO )

INTEGER

INFO, N

INTEGER

IPIV( * )

COMPLEX*16

D( * ), DL( * ), DU( * ), DU2( * )

## Purpose

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUUNduuRxf_DCc_cxxMGvOGofTXGK1qefJiALhcRIB3LnI-JSAcGlfOqqvCv3LqeFUliAY3exjoswYwRGYeJQvMI3O7OHHEj063Dwcj0L8uVBPMOd7I63-yJ0ok-WjZVHPqIutFkmMK2WVL8Foztfe46LIGh1_O_puceROGIWYdHa6nqZVP6GXqXit18ZCX8kIKlYLR7N7yS_0_V788ZW8PU3mC_EiR6idHvY9zq5dGLPHX9P-CB9LwYwr3xzrr9BR9FYK-VdqyEQqISpyV-FR_23pJ62sRJ7SMDFk36BnmQBRF61419nXurbwgrRFWp_fWdE9mMNlXM1Y_GMXUS-d9aIx-MkJ_hbRW0F3gMqYjq2acOZES3Z7c5N5E6bg4XNaby9FsDfeDeoumsfkOwBymPh_1uxLf6jKUd09gP769_Jj7R-c5PBJMWxUSC4gi7ieJAGNhR7n-IMmAsogEeQioBxyMf5IJUSWRBOcXrtLiIARh6Pr2vaKIDbSFgkD-DfO3MLUXmaQIiojZA7bEsAsnfBJ9jQux4F1KrNVKzMV0aVByzdaucJYKJNe2cgv8aYUQ7488pY-CTCB06Bs1qNQu-DCMVMG8BtKNRjjHk5np4PpwkoGCpaV1-Bcg499WZZtRvNU3-fAa7RJQj1qRl1mZ9enERempz1eandkBsoV9VtL532YLTvOXzpnUj5UmDDPkZ6WVeQqHcBiqLIJI6OrdYvzeq_HRrxvyWvwyPj8bf15sxenF1cQuziz39LSjv6itKlk7CzlfmH6tMtFeVzTEv-77XEtUhwZL1qeczPcCqZJpwv5kN4hjfplDKx6DgbyLfXFPAkXJjzUtwwwm9lTc2fniVoxuBQssHxJNoFsql-j6k33QMt4q6cNdN4JrESyizH1t24aCWZMy19pUmuTaG42iiQdYrNh1V507ILMyUikgTS36qvv9qLJfex6Chpvg7VpsDt6V7_6ClU6DEvTdnrlDGvpybYk7XLRwi-V00MpH3llz1g_VZANFF2F3Mja96WOz5wzt4cNodLV9E9rN2VhA3lzhmL_6Otl9x3-G1LEN4_-RnOS39rmtYFRIuFfhXmqMZKheG79UonIuUGuc6ClF5kOdyLUNk_VraTp2XSOqgM_kVHrvE5PsGy4hujJ4X0DqBW1M_RxIdF2QjXdsNArxTm1VuBURtBfi8szuw362CZStBUTt7UvakmZPqrnOtrKHeOOi4_lxsjjd4jldULjr_eSKsqkFG4quXxahOZVSNg6Yys10sQxbjNHal_EiSb3G_IYuANt-BZhsJMXW7zI9yikavI7-nwrJ312jHLPMbORYe7InZdoA5cXylC65fxW2ssSKGG4s6gZNsH5o9nFCWmpkL1tWyHHTWPFlxsGwrpKBQaUcad9KNNmga2BRf1eO0Jz0eNXJiC2Dk6ZiDNymcOdNC2-uxpd5Upx2HI6EpOKcp48KGN6Jo086jtVEyciC2wgSo1CrymDSDlY8WyXfixxEOfgfJPn9fV-lZAaVxGrp2K7Uqtf3XIc-xuDcyfBPmrehk5HL_A6yNBMjLQ1VZdED7AHNMmzXUJBKbGvdaXATvSAFGN_L48rE03o91bahiqgU1E4pogPVGQEqBKF9M68ZjSXjicOdln5V6CzJzYAUGNqQONxqRCzm0sz1ooXAWsJNDieMW0gFc3ne6UGnePdj8mLcpOgBjoEZVeuuG89KPGEAsXyjuK_Qqgeq1z0BhJ6MGozFbgnny1B7kX1wq_OLcUmItxUdQyRzMbZXiJehTlSxuqtr9bLsLCtn1ZgXXC8hxL8X7vDVT_CGWXqw2EBgicjMfQjMEM4tEIyeZktWCrVBFsvH4nwCsYTlZPnYayPnM7GJYOp2_tR7T1SbW7TOmxbMxV1KJ8RPEOw0tW9_JRsdM-NHWgO8XCXqG6n_z05E1RxmeQUFcxYxYLnnuj4R596o6FMJQ-jlzUxsSjstrlka6_unRORSVa1EiLc-9NFPKr48MQgy_rf4eYY4wfBCBYvzy3w83vsXe7e6Vdpi_cg-AfHzdyGa9UaCkhXRZgubRzWqNPYdwFnMtMIInLAzQF7h0388orCvtTa8dOZVK5vRYx2Xu1pOu4SbBMEDl4k7WQM3DwwaF8I5u-l3mrd7hR8WeqRhB5Xa_UUHZAEYcgsCd69aqe4zJViUTVAuKqkNPVcofVcm-s2HHA6YNqzHlrpzHyhX9OjVY9e9Ai2nc-ulQbHStSux5BjlLhQD1Z-PmjEW1V3W5PZo14WjvnY-YwWjRoAtGzbSVur9O6L1OAlsSeR6M2x68OzvsxF1wRf8qXkQMgL2nwAuWQeXjCgGHh4t4Ye2wY-30eEQjye2-9A2jJ6kyNr0HkYRcYEQdlPAE8BBQqq8kCCbCSkrBQnmQ0MMJN1sDmpLbxZw8G9dAhiC_q6EC0FmsO22Gobph-4NX-f5olEZNGyknKUKhMgIX2EbQ6oBDxNDpVSikovoLdkYZPwnHA&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQOL1fMTMwDS2V4XkL_gmAb4Rs0bVAXBe3bPw7Jyo2vGjFDcNAtrb_-wKZ8f42pXP0fBFBgt2XZrlKMHhp-9PeUNk0Fqg)

ZGTTRF computes an LU factorization of a complex tridiagonal matrix A using elimination with partial pivoting and row interchanges. The factorization has the form  
A = L * U  
where L is a product of permutation and unit lower bidiagonal matrices and U is upper triangular with nonzeros in only the main diagonal and first two superdiagonals.

## Arguments

N (input) INTEGER

: The order of the matrix A.

DL (input/output) COMPLEX*16 array, dimension (N-1)
: On entry, DL must contain the (n-1) sub-diagonal elements of A. On exit, DL is overwritten by the (n-1) multipliers that define the matrix L from the LU factorization of A.

D (input/output) COMPLEX*16 array, dimension (N)
: On entry, D must contain the diagonal elements of A. On exit, D is overwritten by the n diagonal elements of the upper triangular matrix U from the LU factorization of A.

DU (input/output) COMPLEX*16 array, dimension (N-1)
: On entry, DU must contain the (n-1) super-diagonal elements of A. On exit, DU is overwritten by the (n-1) elements of the first super-diagonal of U.

DU2 (output) COMPLEX*16 array, dimension (N-2)
: On exit, DU2 is overwritten by the (n-2) elements of the second super-diagonal of U.

IPIV (output) INTEGER array, dimension (N)
: The pivot indices; for 1 <= i <= n, row i of the matrix was interchanged with row **IPIV** (i). **IPIV** (i) will always be either i or i+1; **IPIV** (i) = i indicates a row interchange was not required.

INFO (output) INTEGER
: = 0: successful exit  
  < 0: if INFO = -k, the k-th argument had an illegal value  
  > 0: if INFO = k, U(k,k) is exactly zero. The factorization has been completed, but the factor U is exactly singular, and division by zero will occur if it is used to solve a system of equations.