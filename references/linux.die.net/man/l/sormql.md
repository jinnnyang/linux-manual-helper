---
title: sormql(l) - Linux man page
source: "https://linux.die.net/man/l/sormql"
---

# sormql(l) - Linux man page

## Name

SORMQL - overwrites the general real M-by-N matrix C with SIDE = 'L' SIDE = 'R' TRANS = 'N'

## Synopsis

SUBROUTINE SORMQL(

SIDE, TRANS, M, N, K, A, LDA, TAU, C, LDC, WORK, LWORK, INFO )

CHARACTER

SIDE, TRANS

INTEGER

INFO, K, LDA, LDC, LWORK, M, N

REAL

A( LDA, * ), C( LDC, * ), TAU( * ), WORK( * )

## Purpose

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVo_OmsixG6UtYVrrRlodedzYdn4XBw2LQpN5gsg0V5kHNzNntn4G9FN46lOGkFshIMcnSsUnF_X-IrGX77Tv8150w8A9P9eVSpc3F6fuNtVCT8dyIkFuwgfdcQ0GVPO5w3VXz49rw4EGaMlrdKOsajz6zEzb9Zc66rkpeF5MJ2-M7XNNZaJGWcy4fXQiSzwwtHDmQBWwDS5tdXHONdHzMCsVe7jxTgxhJIpWfdSWdGxkGbWGns8ZOHfPzTiLLZalrI7WuT66rI05huaXQjCyyDVTIOVU09sZ7DKaFYUSWwu6c1vapxDIPtA-3WRNg-yMxYfqgLTmnXrzGf3-arrjBcu66ovvxPyUz5TvIm6VpJRg0nQTz7rNyCwkinLnFS8x0p4L04lWidAMYARFg-FGXHsDQS2kdGbqaqODPgYBQSdklAw31UBkVW0zGsEdbz9usXzMtxbgOQSyOjOVw3GBtAyxOYjojoGCKoFy3h4Ie-NevGa4kV8iNiiYtxKAFT5s1_-5P7T3sxANVHf8Zdp6MyQ_w6MAXxWCbpM3K70Kxf9wMFkbZGLW_VGyYF2-woupDQZ6ejjiJMtqYeD7tyoc2slwGzP-J7iVvierCaHBCER4hQQAvDH7-eH06gGr3wfXKHhT6iYaBWuIZad9crxBQoywyD__zOvilFDAdr08HY8H5SDeeOdlBHO3QXS3Z9R1K0e2Ri5_V0qZqNkXDUG4bjlwD3cLs9w9CATmqthSf1fzHwVZmhYs44hUmvlUz2Zl5rYNAO4MrDtCkndGP3-_EufLTy1jWDccIeRryfbFupeDXu4evFgLuMWh6D7JxtZaV8pkuGNwmIHXFtj4ElthOVzAgfshCRyeKfKJU7RCbNh2YXAeg3TRSfY0logZ-_xBUeUd7D-1jXaOQiEKIt7S_M1hYWW6NuQTJhAUcVKeo8Z4VY9af5F8cS9B9KOa1CiGt3a0RTNOBasZ76k_GUBBdby-BzzwhpKoWHaOAiUpsoW2vK--nfkNX6os9coubMBX_sWiGeTL90M_TLf9Lpoxqq9FoMtXXst0a9WvCNFoUSNbUtMm-AeztkuxXf5tG7SQskR7IYxXSgmktDlH6Qd_YADTHtSIlWuAGjBr4UewClXDa3In7TvEJC0d8JvqsGO_u3tnStVxoV-k8vEc03KvHOvhfggDZraj1JQA1STuPKEEdw1ETWIyfmtOGEvPHujGNPFEO1BOJ3Kz2_pjlVtm8oDk5DGkKapcXVq1XAPKaHNhbQe3MtLPbjwaQ0PW1TYalppxIIIO224NfbSEaWACEwjK6ZykysI10YxQ2l2ADnQDuuvvP9LTSd6KS47QL5pE9i_Q_wb5B4lnZHec8Xa6JuJ1mxW8SBVaK0zm2tkjD6jSM3taAd0RvCy1_CSBVXx00Oy_pbgTnpCiHOoHuQyggGEMhp4KzNAHjfvABgFBfV9JE3FEg4FQlYB77-MElPeyJXh5bhPCUNwsl7BvTG0b3P--kSloYnQbsJkBi-d04pbz-O1tTdvmcukQ3ZdHb0cWeIvTeLtViNK_XNLy47csAsmMfi1oOIr5EaQLOsTxkX4Ds4GpING3fgkf2AHk0Bx3nH5J16JcJJP5bzo7bQo-A_B7_v-EuzzOqAZn-5kJzMEcX11pJwY29zFWsoO_IOcaSvkw1b8Y5uOfBT5vrk87JPJBWCcmg1MsqnusR64CdNpU0zTV8_oo6prQ-bGkfJorYtNBRkPn9_lRGxYyKsjsH6MUJD5TCj2hMqogJHd8NpyNH1VxEnZT7t5v4XPvrg8roi4xUZi9HxqVPrBHZlLR8atHluruDM3Sznd1udtdomyU_sPLeLyVQVpQZTZqGbaBEyiXA98q6wqBNCmkbcPV3ErDDa6Z_e7w1TaA6GCbDEVJIFmfhnAMrOapSlPkXKtyKIG60qiffkeMhs4aNJrS_yGMakwSV_tly1lSJ2zfaQf114BeFWV7Qq6jk6vJ_LfwB0kcHLF-BqYuC6VaHQx3FooNKDv15_OIyJd-2mFWBb3iq7zDgdyFE8YzM02Z6ECOrx5mwoFjrGGE5fF4XhYkHQL33Zk9XKaMr_NClhTKlF5cgd8JLxg73Yb6B4Hw7OsVLbpMgMhW6HY-8KcZKUOSNR3A1DWtgldVxLNVdqRCf1d1NCzmidCwBnACMtUrvz0e42leUtWD0hZ_Ze7Duvx_ldn6CbeIQJ_5TgJ8LozH_Mk8_kN2saVPRkki_Yx6lAZl6IveI5yVsQ6dAtIirKdiOVdZCnckjqwSfPlffKB50umRrbXolMEKrJ7rryAv9O_UnF6jzXhackJK2_i0mnbhZ2SUFqf1JXQ_4-sASxfdFA380JNvxLPIIxGG0oDZkwZCL7chm0r-0SxE-9k2NcwpcuGQzUY6zve_RHlWBFjFBljl6wo-j5-3frxxFStnFE-N2yvgT8lAmd0EEfjRj2MyilEB_Hu5cSVHF6Spno-GkC2F0eEEv48qUo6wRLvEoYvQIf16P7UjMD9E4Z0QAcH7SMCtG6nNi-3nb6Dkqr2JLUDOPbHPSlAtwItpiUhg&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSJG6uNEBiD5h1D7qF32cVUxE1n9dNa5DKFWNVR_ZOeWTBTreMc7yndkDs-BXSVV5AsPEEbHW8mZKJVsri1fwbIbqC02A)

SORMQL overwrites the general real M-by-N matrix C with TRANS = 'T': Q**T * C C * Q**T  
where Q is a real orthogonal matrix defined as the product of k elementary reflectors  
Q = **H** (k) . . . **H** (2) **H** (1)  
as returned by SGEQLF. Q is of order M if SIDE = 'L' and of order N if SIDE = 'R'.

## Arguments

SIDE (input) CHARACTER*1

: = 'L': apply Q or Q**T from the Left;  
  = 'R': apply Q or Q**T from the Right.

TRANS (input) CHARACTER*1
: = 'N': No transpose, apply Q;  
  = 'T': Transpose, apply Q**T.

M (input) INTEGER
: The number of rows of the matrix C. M >= 0.

N (input) INTEGER
: The number of columns of the matrix C. N >= 0.

K (input) INTEGER
: The number of elementary reflectors whose product defines the matrix Q. If SIDE = 'L', M >= K >= 0; if SIDE = 'R', N >= K >= 0.

A (input) REAL array, dimension (LDA,K)
: The i-th column must contain the vector which defines the elementary reflector **H** (i), for i = 1,2,...,k, as returned by SGEQLF in the last k columns of its array argument A. A is modified by the routine but restored on exit.

LDA (input) INTEGER
: The leading dimension of the array A. If SIDE = 'L', LDA >= max(1,M); if SIDE = 'R', LDA >= max(1,N).

TAU (input) REAL array, dimension (K)
: **TAU** (i) must contain the scalar factor of the elementary reflector **H** (i), as returned by SGEQLF.

C (input/output) REAL array, dimension (LDC,N)
: On entry, the M-by-N matrix C. On exit, C is overwritten by Q*C or Q**T*C or C*Q**T or C*Q.

LDC (input) INTEGER
: The leading dimension of the array C. LDC >= max(1,M).

WORK (workspace/output) REAL array, dimension (MAX(1,LWORK))
: On exit, if INFO = 0, **WORK** (1) returns the optimal LWORK.

LWORK (input) INTEGER
: The dimension of the array WORK. If SIDE = 'L', LWORK >= max(1,N); if SIDE = 'R', LWORK >= max(1,M). For optimum performance LWORK >= N*NB if SIDE = 'L', and LWORK >= M*NB if SIDE = 'R', where NB is the optimal blocksize. If LWORK = -1, then a workspace query is assumed; the routine only calculates the optimal size of the WORK array, returns this value as the first entry of the WORK array, and no error message related to LWORK is issued by XERBLA.

INFO (output) INTEGER
: = 0: successful exit  
  < 0: if INFO = -i, the i-th argument had an illegal value

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWzwnHzgnLepRxu76xERCJuhHCNS0AiVLnnVn9cyL4M65pR7P-mfiVczFdCGMSudl_IfaiL7EGQuTmUHnRnBWDRK5XKRnUgEog0ZR-Jy9JcgvNHO9wVfyDsdHtFOz-6lqkn_RMvwasx8sXOHjilz-SiPo5Lbc8a8fbhGaGXK5Iul8bG8S8Brah4ZjWQcMpX7QTI4b8s0rYaMrkXqZOE7DLYziCqoALWpW650iCGIFJr6zrPXEZZNIHBVbVLFSQ8jVriIthuO5Rie5UTdbY-INhLUeSvP5c2PCqHbzfEVsrZFI_GbolLu4MJ2-JVaBm809S-WRZj75BgpzQRehs0fRtVLZfqAN1K2Uap-s0p6SLotkHOJOPmngy9TVTlI0oBeJtfGXH16LcvYZPPq76XNBlB-4pWJad83I6LWdZlLow_HR0cucwII4w1-l8_r4fgZtA5uUGAfQd5-gcD50Zrz9_8oNAnFJZ5jSyRwXo1eVzPkNkhowreh4Sa37szFgrPBe3bRAq5FTbJXz13v2nRue5ebor6-3URoEXsJVcZGK5StLexSWXvyYsPhXgM05zdPoDyxY4LMq4MxvhtyzPVpyKXPdUEgrddl0X_vk6V2p_-aysbE1ELGhIRgmH4M2A5Yp_WWJcutAcBHsLlNu1nE8BQW8NH5IKRlwE-Nu0Mvspr2d1NfovEkUrZa7-GJNE-H9tZ-CupD6hVT4ZGjnRs2HL0e42Zfm6Qy4Tu5ZizoQtuRWaYXbKqrr6PsYRrLoCl7Sr9r7CGwFx-k6pfwMB2LZ9lWAbiP29l7eLigu2XOyt-XeClRups-y2j2_lGUo2WSjJIRJ9LOj217lcxCcmfCQjklNIr1tC1ClEzcHnrAslt1HG8JcUShs8Kgl2SpL6ar5FSvoBA9k__rLq-9ayIQ6JnyGE5QIwNmy9kqKhb9MbGVls3Pmvr6UQEJsS0ZTU5PSBUDw2-KvIENRLko4YgvZWjPotB723hrDMuBC2jgSRRRm44usBKY2VwJRV9Q1ggiVPDt1Lzd8bDD2uh4ef0-0CF3Un9n-eRoM3-juqPnejqJSd8HOci1Ohwp4HOtoPIpCQDhmAiY6_tG4MiHChQKj1yWm2DdhjVZZarxckEy8l8HV3I-YrIfBBPiFO518shLythw1e0IcC9xMoFvS-V2OaEzPobPT3xS3gXV1GuYdTpKJhZt1R9wlK-fYeI6FncMpzk3wD_1wZAXDk6_UAFCcndbtJcpZMZnJOpa9I4bmiCNbCUQtHh5NADiAckz69eFYFDP8aC_uTfbYiZeGvHokzyyT-pQ-PB-rjRGj_4VIa1wg4PQtg2BI0lbvzDdinMzXpMJjPNiFOd58eLAOJmU7rnIf4FuZ-G_fw3pKAKoaBBPgPygfA9wZhelNtw38YJB83aBtCFjo8nAhDkhV9yD0HZQjGcFBgB3hxOpuRWabupFOKFr1WubCOGVwSbQOXpV663usShW7e3617Id5_V8k348p57wDawjlFBnLG88EFlJfQ_OAMZxMDBxKAmEh0yHKoio-u-H5g9-juuCMygpqn2_uHoUBGNe6yggR3dXwwFLGmwvbmVTE3-ESK7HrdnsC38oxTdNLKgEccNon1dHgj9uFo_ibZ3M1su-q2W5bpc23E2Ip6x8NKwBiw_ZeMl5Dk89WDkicCoO72UxsEAIngTofHLNfk8JMg6slq04RlyFZ-ZcmCl6khM0CfeATqyBudzuuf7Id2L94tLqsAsjaJIXieUeU8TxGJLuPSWzjKd3mgsdZZQh3bwIhsiXYizElsM27FkVIAYI5xC_ctKkTl6Q6ZesuoEU24C0f8zlTdBLoy-o_xBOGyQQEoJNrmt9LS8TFC8K8DsOTDuFhttLIVcZUzL_mDhRyOnkZLr5uY_Cp_KiJjOmN3aelmgRTI2bPxKLJWP_Q5v6UOeuPMqY9ShInwhVBVxmfTsXbGOvyUx12m4V-O5Lys9DI8XGoiQi0z6A6469CKapFboDbXQjAlMjisZTGoZisHrxrdpHiKJFrFyyHlV-B7Ncc2mrpnfVv0NZwAO3rWJEqOo_u4lLjnB97KzzVTpKBDr-vk3hfmGYwD2tQ8_fpij4I8frz5-op-PoDUW2SSGc5xOUV6bUf-QnsUTJMdanx-A6bYQ-RxPZOPCldNrFMEPa1lXwnXfotMsI8BatyrWD01HaH1eYH-loLMmo9EH90C3zyFlJdGAc3NUHPFcCHZu6lZVMbf_9GkexEpLKsU6HWb8aBIsqmADvHC5IIqneqdSlHyA2s24FUNVADB39qMNILQQouo3ctUDeT2MViItKsdt_XftUdxCxqUuPhTFsVYH-oTAX9F5Akl2nwS2IAQWx3INxJMFgpZeTVlbAeY_qzDelcMv1KQciT3WjkHnb_vzFZpvl3pBSuKxmBhqyxGV7eZnAlU5Wq2vdiGU8IslQ6SCha41pTFmW17OeTOXJj4O4vzRTriM_vj5GS4rpMAP1d7Duwk&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSmhZN4xwtAByQ47TE4_u2fEqf4GAISbsS3p_dZLv7sl1aB1y0eBJNovgG2V7DpoSKSyp5ySc5bQExWDRs5h3K6evN8sA)