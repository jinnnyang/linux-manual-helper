---
title: dspr2(l) - Linux man page
source: "https://linux.die.net/man/l/dspr2"
---

# dspr2(l) - Linux man page

## Name

DSPR2 - performs the symmetric rank 2 operation A := alpha*x*y' + alpha*y*x' + A,

## Synopsis

: 
  SUBROUTINE DSPR2(UPLO,N,ALPHA,X,INCX,Y,INCY,AP)
  
  DOUBLE

PRECISION ALPHA

: 
  INTEGER

INCX,INCY,N

CHARACTER

UPLO

: 
  DOUBLE

PRECISION AP(*),X(*),Y(*)

## Purpose

DSPR2 performs the symmetric rank 2 operation

where alpha is a scalar, x and y are n element vectors and A is an n by n symmetric matrix, supplied in packed form.

## Arguments

UPLO - CHARACTER*1.

: 
  On entry, UPLO specifies whether the upper or lower triangular part of the matrix A is supplied in the packed array AP as follows:
  
  UPLO = 'U' or 'u' The upper triangular part of A is supplied in AP.
  
  UPLO = 'L' or 'l' The lower triangular part of A is supplied in AP.
  
  Unchanged on exit.

N - INTEGER.
: On entry, N specifies the order of the matrix A. N must be at least zero. Unchanged on exit.

ALPHA - DOUBLE PRECISION.
: On entry, ALPHA specifies the scalar alpha. Unchanged on exit.

X - DOUBLE PRECISION array of dimension at least
: ( 1 + ( n - 1 )*abs( INCX ) ). Before entry, the incremented array X must contain the n element vector x. Unchanged on exit.

INCX - INTEGER.
: On entry, INCX specifies the increment for the elements of X. INCX must not be zero. Unchanged on exit.

Y - DOUBLE PRECISION array of dimension at least
: ( 1 + ( n - 1 )*abs( INCY ) ). Before entry, the incremented array Y must contain the n element vector y. Unchanged on exit.

INCY - INTEGER.
: On entry, INCY specifies the increment for the elements of Y. INCY must not be zero. Unchanged on exit.

AP - DOUBLE PRECISION array of DIMENSION at least
: ( ( n*( n + 1 ) )/2 ). Before entry with UPLO = 'U' or 'u', the array AP must contain the upper triangular part of the symmetric matrix packed sequentially, column by column, so that AP( 1 ) contains a( 1, 1 ), AP( 2 ) and AP( 3 ) contain a( 1, 2 ) and a( 2, 2 ) respectively, and so on. On exit, the array AP is overwritten by the upper triangular part of the updated matrix. Before entry with UPLO = 'L' or 'l', the array AP must contain the lower triangular part of the symmetric matrix packed sequentially, column by column, so that AP( 1 ) contains a( 1, 1 ), AP( 2 ) and AP( 3 ) contain a( 2, 1 ) and a( 3, 1 ) respectively, and so on. On exit, the array AP is overwritten by the lower triangular part of the updated matrix.

## Further Details

Level 2 Blas routine.

-- Written on 22-October-1986.  
Jack Dongarra, Argonne National Lab.  
Jeremy Du Croz, Nag Central Office.  
Sven Hammarling, Nag Central Office.  
Richard Hanson, Sandia National Labs.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUZxFBRdhFfnO7vyHSSs8yGmi_2Vhy_Ws6zf6uoAeWZ1BHRk_j6-KNdjDda0sBmx8JCyPySaDmPxQ2qxk5ygN120FUxhGC8rz4yLUgyX4LzfhF-EiMycMJjojUJoOFmpF-GRJJnihM-JHRP8HL6XUUURSHvGTwgBCK6ZTuXVeH_7sqqcYGgrXSh03ZqXMZ4fPnkbFRUAQIIAOpXo1uGxQfAmdtm7r6YYF4hiUn9pMSmQhbl52JkfHCWE4Ju19zzfb5sLY-vNNavGYxHPZQVTclQis9IPq2Q0qJN0_Ri92y3jW57qzc33DECkT06iyPn067txE1CTz6aEEXPldOlf0HZhQP17DpWowby-vl8vErP_C_M7iPMDWj-xzdX1UyzfGykBJtDEDImkKdAnDN9OWgPUiKVKiJyNa02TT9Puhrf0bUoFt4Gq7T4j8ryXD1fe2hL_vr1DMkxmCrE73I440_In16bnEmueYB9jr4N0AjVOxUp7NNOZm8geAf9sAKtokg_3lEDLTAn4GKzEeDzz9vFrJJ10kIJlbq_QBGR5qiH8w4Ri_IKKIwiYhPlZJT97onY8vhADQvfhBRE40rlpouc7epcjwkYeVdDMfbDPhJbnm5IBIs8FWglvN08H9jB3KkJFBoUjMh7U2TWdNvaGnaHo2HEGDJgV-am0-eaWrZ3jocP_pznn_iZZZtxYQwZK6guRdmeoYv__ES8A1ty9zkZ8nWSTOtMssD0HpHXrh5-KPtyis5tsWS4KWFLoGfayu69t3A4OhiqF4V-bGn-haOT51y_D4QDzKro1l1J_GTI8lqxWpRHg1kbk7U2Ugwut5d5Q-SAtuo2XYf_mpdK-73u-c1k84XxW4wOCE3_YmCqC_iUvRhCT0CqnIL5ACCXbygsYSn4qpJT13SRTbqfGJA66f2E5tGst1TMXvhS6muCWJLDG363X6Z92dZTLsovCd1uegirsg5jGqTAPBEkIIN3UJztxNF_q4ZQUlaUfGr6VFyxnnQyBHJJcfNvhE2YuR1agd8h_OJYXXfRZ3OfKK_dY4n29gkaVXjKcDKJlJF_mhbqpes5VatcMqlvuAZp0ZKHopUdJS_pb82rx7n6Rtk147DN5IK6p5ZmpbwWmEirvhgW5OstFHMhYmBZYzwN3o-imq9GbQD6bm3TFPo33y9pTTPUvqKTrRalUvGuJ4Z1LHjB36ObIQEFDFTgHMxt5EY5xxVegrxeyLqQaM3QRqJbZI8riaWMQz64vj59OcUP1DnS-rwzNVYGOGkb1MQ8HeRguA6JzOayfE1v9W6ovSwV1DvLomeF1T2ve94L7EcpRlpDR8nt3TmXBO-ZVGQjVkGs0j8dMo_w-0X8SlOy8KwywUi52z4q1yAtCpzXMko6bkmGT-UnZjTeL40VdcH4K-7_B5v3-MWzbZ9b99I5RihTpEJxvVBHEXWZWfPdmohtplDiWLzNsKXePliChFgL1SiDpUC6bdTNauEt6oFTlBlFnd-dt4YTR6ZwWu6C1aaNzx_DLjylF5dehaEU-jXmo2VJa5cmeecEKga9cIcyXDOKcpQaW7zxRLi0ME14jN-E4GN18bbSeYHSsS2yeehAYMYSnz-hC17ClPiOEOgKpLLowysQMQvLpyEFtP3th-33RVidn_Z-ecRL2ZKTGD-hga-Se7A2qSnpetvfhkps1135CiWZhHzQlXjvJA0Q2uiRTudQG9bYnCkTM7WYAClGspXgi3ybw_IXUHlesOYHKmG8tWqd9jf2rEtq7HD6TO2Vw0b9J-lMocPCvO6u6GMVKoND7w6iAcPw7Y-GgNHn6bOVXHPQ-ZeZhj7iOACpghJrWQacveEGEcSHFp5FaapDBy2oS8wfmbf0aCZMC7gw6Bne0m8OGBH-gaPlKdCT29h5BLM06A-QVULjlKUZm1MMfx2riJ-CbNGeobRP0iQlf1nYCkytmRszhVZan_mKGJ8CCRJP3QP_-n59bGIbBMB5_7clsoHrBNWyYr_LWdUluSDKADcoTTCwC83PORu2K9UTdfc4bQvRlc0O7mwnHGn42G5my0CVmD6-E1Gj3mMyQYKugI-FFMlHPmc2liPKDTW9VHL_TGIrXJ3sVKKaOaxoDNL8z-xKWEAllVp51tCvDgmxhpvWGX7hlsWlx1yz6B9O4xmPyZIsylZIrdqn4VrMSfE7QNvmpGFicWSJbxa4GD2ELhBhSkEqSbqV4KZOBG2cv2sByxdQucUoTri2B7v5srX617J0SLR5zQbMrw-ZoDWdu5IcIu0vFA2gidfkjoLzpIC2J6Ln1p6i6dBvuO1AINBQTV_cq5cd1brvqSecEX7bq2mdotDvJ2pybGIm-7ytPpEzwpDBX05SD8NqFm0eQ00N27FBcX9eMDzrkPIocpf8zXqXJt5O0IIxbmDXHtg_oOKoB3ubFovr5BLZOi0s0jAzWT4M_5t4wM8cIP48BhgFatSny8YQI6dovIyATYXuepm9L6PIA5WbdGBPGAFSf3N4sSLFgE8ej9bYPJveltYc&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSQ0hLhB3pzJHEteYI2QIPFCyov1Q32OmupGT_vKTFC7LNf8BfriNRLVx-k09w2gg-By7q4nbAkl91KiR4HQWalpD7VxA)