---
title: sormrz(l) - Linux man page
source: "https://linux.die.net/man/l/sormrz"
---

# sormrz(l) - Linux man page

## Name

SORMRZ - overwrites the general real M-by-N matrix C with SIDE = 'L' SIDE = 'R' TRANS = 'N'

## Synopsis

SUBROUTINE SORMRZ(

SIDE, TRANS, M, N, K, L, A, LDA, TAU, C, LDC, WORK, LWORK, INFO )

CHARACTER

SIDE, TRANS

INTEGER

INFO, K, L, LDA, LDC, LWORK, M, N

REAL

A( LDA, * ), C( LDC, * ), TAU( * ), WORK( * )

## Purpose

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWdWVwWdL84Zm7weIEmJYgZUy1QHdwOu9-FxCVVRWO1_6rtPzcqV0lqH2Tqh9OH5oCJbN4t9O9GH91182q94mCGVSwvbFBt1w4CRyxBq-MUXIR5ghnIRhVuMr4flJt3oU5h7ZzQSbqFwtodOXLIQ8emlPyYxAKirOQ3VUvpE9al2OLYrn8hL9sQsFoIFnnAiWF6D5GTLpvV76jqf8qvOLvAysAwPPJw6f3VKBSxE1ILbydgNv0qEt2gS-vV6oVCJCvuIEWjtUoJiWeTLcv7QyTuurXAgZbVF3bg0WH4_WdqS-GsNJIoHpNG0CmfCjWWER0f46MQDyCke15m5ijWCdG7UjfkU73yJoauuVw00mUceRKNwC9J_cpTsEut20K-I8-oeSLuhzGhvW_uf5__FC2k2NqIjU5ktD_wNNklDhnx3yjYeZS8YORN2HSzw1NKlU_8oS8z1fp0jZlgHyXk6k2IIsYMxpsUbR8Qq-M8eJgKHlmRV1ode2LVIkCAnACPvvzWV38sX2VfCFcjx_9gckgKJtoNH1V6qAMTHmYwPFX2kOv5zzoIWuzLiSw8fVahRELED6Aok2Bis5-0epnHvd0oFQsI7y7qII2iKoJ6h_qwM9Wt0QG9lLrY1A6AgVT9KPRcPW0tbHclkgg0OHw3ReJ1HJqdCusVKzmsQMhYMj3lUrCQZhL5yoOjzm2f3IGry1AFGHdj-Wps0cUAHppNK1WpDQJpLwAUxksp1QQkHFs6vTp45ujrLkCJw50_tpizGsSRZYN3dEUoqwe5rh4uXWSY7wJmhvU7nxiKM-fS9PnqqPtbQk6zA8gxEz0UuUQ9D9sWjqh1jeJrelbj7zi3bHiVf2unqIeLIXeqVM6cDOfDEHLAXL0_szEaPeuTVR6rSmO9JjthxDZ7L8_uowH510YUe7uN3c5DMDewYXHbOxEbW5gsFdJrGdEXV6rQ-cOQ4O9lLApPLMCpmb7Lxi6qtaXZAq6fiz9foT4vhCHRbvT0De_rpCkkfzvhitf8R8Nppy8IChb9iH9VU2ighIP-cu8v1MUTuDoW2f6yKijwry9i54mDb2dJX_1urJzL3dU7filt_1Ptm2BRqsCwPPY_f_kFqfP9e7WigFxY_r5MSp5vSqSn-K3AkXkDPjTRdFvCEemZ9zcaB1Fmf2l7kuxF5yg2R0tIbxRg268IDKl7dPW18JYjgOtBOVS8VRqNV2FXlKNwpBBH2Iq4jxIdaMwbtYUJWtsauDR8o9zMmMt8PdNnUTHhDSYDZkiQqPzcpXP3NOyovY8klmz8TEBdFxhlo_hKjfehgcsLFQNEVzTo8kZ3JSqzxhm-1vc7asvkdBqiBAcSU-sRc82rqaGDwaqeoOc4xGy__Vh4XhjEuO1kR3lLc1k3kqZXjqo_vxYQVVXS1iegYe5ShjA8Db95PFbTUPk8e34XefbQZjAKJEdJEcBP_jrky32nZ5cIqVTwryIQdRr-cisXkIx1z0D1cryLmBi5Cak4SqCPYoaAVutzpWiiO6biSypgXbSEsOSL7C__Wjy8SJ-EMky11NxrPflgWYO9dMLIjshQ4VF8oPdD_PLNF2CdC6tp7Aketah4s5H1w11KKAFeb8BWg7SwwL3oS91arg75Erg40F2x4GW6ufXHRtf7nRf8lZVHvd0MoEu7ATq5rd46ZUoPHegOAREJvx5ZyLDU7yUBYJhCTL5C9AJ0Wtr5sykP9ZLRgRGpIuEykIKgZfJxidZfhAdD-lpblR_AVMLhtynvsPtsqkZEPXx-Bkg7rNaLHjVQFzGdxRHh1DuNcB4p_leP8Ao42yHwQtPNBg6sQIDlPYGtuzrdWlktS_L1ItjXbqHnWt6WmI7RX5K_SaRWXW628vgiYs3Cj1K0a_RIgqQb3UcUtmY8d0ZkC6BjGY3VyUnloNRMhl6VHBZOIHxjpe4xfCIx0_pmLvO_hhu8dipw9Y07yJ0uvKyVN9t4O2HIwdRd1261aZfZRwPqk1CLi6dOqhd2jNBz7wKjQaqxDPQixd-5w-5FUE9mXPppc5o8d0pYfs9SJ3yS8p9YJcbOzmJewYWX3vAGq7ZBcEvgWXbKV7P96fc5aEqheYl5fwPZe1Bp_c9kiUrVzah5v1fl0rWLoU16kODDI6czUJE3R01nUeRCURKKO9HLaTRnm7k7DZHWhnanNP1ZCOrNnpmuE9AQZ6Z5TwxxDSw5waDZQh7bAiBSz7tP2d-4pJ1ORlddryuNvLP95VhxGRl-gegu8wqC1uUJ_evZoOOWGsoqxJJGtk1kF7ufkf1JvwpB3mFN_YCRSK-vVZaW_x-o_PKChRNvRb7dkj5fRe_gw2W_RVkglhNwxGW-yu6pZW1hSS13IoZlGOZp7tIzF0xy2hh0TRjjFkwynx4ORLcBFCgEaibp1mmh7YgKDGRcdqIT6CMUa_Bs6T76SK2oyXoJHrWL71bW1SnP49j74mgSS7munoKDafTdS86ovTvuPYVvBabgxhgV2Q1X4a_Hl3I8WbIN1dj_KA&opi=122715837)Learn moreReplayLearn more

SORMRZ overwrites the general real M-by-N matrix C with TRANS = 'T': Q**T * C C * Q**T  
where Q is a real orthogonal matrix defined as the product of k elementary reflectors  
Q = **H** (1) **H** (2) . . . **H** (k)  
as returned by STZRZF. Q is of order M if SIDE = 'L' and of order N if SIDE = 'R'.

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

L (input) INTEGER
: The number of columns of the matrix A containing the meaningful part of the Householder reflectors. If SIDE = 'L', M >= L >= 0, if SIDE = 'R', N >= L >= 0.

A (input) REAL array, dimension
: (LDA,M) if SIDE = 'L', (LDA,N) if SIDE = 'R' The i-th row must contain the vector which defines the elementary reflector **H** (i), for i = 1,2,...,k, as returned by STZRZF in the last k rows of its array argument A. A is modified by the routine but restored on exit.

LDA (input) INTEGER
: The leading dimension of the array A. LDA >= max(1,K).

TAU (input) REAL array, dimension (K)
: **TAU** (i) must contain the scalar factor of the elementary reflector **H** (i), as returned by STZRZF.

C (input/output) REAL array, dimension (LDC,N)
: On entry, the M-by-N matrix C. On exit, C is overwritten by Q*C or Q**H*C or C*Q**H or C*Q.

LDC (input) INTEGER
: The leading dimension of the array C. LDC >= max(1,M).

WORK (workspace/output) REAL array, dimension (MAX(1,LWORK))
: On exit, if INFO = 0, **WORK** (1) returns the optimal LWORK.

LWORK (input) INTEGER
: The dimension of the array WORK. If SIDE = 'L', LWORK >= max(1,N); if SIDE = 'R', LWORK >= max(1,M). For optimum performance LWORK >= N*NB if SIDE = 'L', and LWORK >= M*NB if SIDE = 'R', where NB is the optimal blocksize. If LWORK = -1, then a workspace query is assumed; the routine only calculates the optimal size of the WORK array, returns this value as the first entry of the WORK array, and no error message related to LWORK is issued by XERBLA.

INFO (output) INTEGER
: = 0: successful exit  
  < 0: if INFO = -i, the i-th argument had an illegal value

## Further Details

Based on contributions by  
A. Petitet, Computer Science Dept., Univ. of Tenn., Knoxville, USA

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUGUNCM7PTFXfwq5XIkfM_bvbCgHtvK5rxRlIJ1sce-gE5Ruv1o6FWYjgxGMu-l53O5Lc6zUohoPuCVOcEGFp1fRZEQhhNPxUb-GszN-L16L9w7tY7AX9N0549k78DJKJLGFClJFzQgysoepeym-9Gq96JYY7_Q0tfx8-5cM0-R77acjsMjc9PI8H9VgaoTt44BZlHdJs-0hSKO30Vu-qgqw1mtdxsFSvyrlVCZ4H9a5J7ygufU1TER2HMAfDLHkaIro-kdk5MCTZYQ8-gAj4lCwyQsUeN3bQYkRv1DyEsVsYOYWDuhpqcBizwgrNxYViPHBlyCujqpmqpboslj6HEOchIONjFNWMWKlTMWwxFTNMsMq772_7Tlesa-3yf0s7KaAsu4W_JrnLcCNkdUMI7SwAquB4c6crbkCbknbRUhTBCT4SJP1bFvmzIOgPdXPdxo5Hfh-E13x8PGd3DQvcifEf84MdfaPZVgp2bmhozwf7cc2hmbw6kK0cP4WR3TU73TtB8_UxnTmALlEU-lG4E6t0HgPp-glPgq5BLLRRZWPiFbu7XoIECYNWGLoOuVvDCfOgZEwjOzkMRNfZpUnGpqAqjBce_ZTzcXx3-pZrKefXcqf2Xb0u2j-_MnKILoArsQMirnI0gsmH7UPhiy08wwEP00MI9xtFtjO-KkktjCA2-WT3awpaQAUTmMSUnIL7J4K7vxgsheZaJsKHqG8eZ771FOtD7zVrnzqUsz499xKefW6hkprAasAcT3JsRvDlygn13GCacw-1wKIN07XQkFBQqwrsnrd8RIDMMMjSw9g4aQBEsc9xPNG1HuKl4E30O_KkByV5_kfR2t6JHDxDzBLFpC7_ecj4P65nnxzMAyN08olDRpsEO5vnti4f6iOTMJGhso9RwQmehlQAuHtZQEq0sQxPgHVuobHjCfdmKbPSZFsDO1jwWv5zDqpAUkRSm4lWil-DQ2Eg6gKnOtbDVqGbo8VTcoo7UV4tCreMuDMVLIYoDiKXWUdFsIHjniFSaUy3zEI7P0D7Dj-d6M5CoO_cMmYcB32vhMgzIbTUBOqMnMOFGi2vA06RssJH2rWyZpGsyw-UkJ455DfDFXFp9j7X8O6WhoAcclAht9HkWF_mQs5_4o96hNWbxKkhADo3jKZ61u4L2E07ioEhUK9hY33zZyWENJDqZ6cr1j_fsLL5Gd2AaYgggl0oxFlgiATd4xU6SJ3fvrWLvZSMHoqY1W9El4yqWRxaxVzyvQomV0eaVY46m8eqGZFw9IgEmC3_jEgKwk9miCvSMImJDivDwKAZaHyQhmd9cxHAOlzspmGp8j1igQXnTI1_oSkuqtbFro5E5yJHOzHWmu3gpdvJVPXDntxRL8N8OSwjZ2keqMcqox27G5csc4vXv_aEumI396uMd9yMX_PTjoNhwGcIxBJmNrzAH9GV2y85TEfSqbiqs57myili1DzyBr7hKEK5azrBoHvv3eJqJtXWWdnvZJrICve3QNfA2gpk5_YhDQbUmiMZCJDk-zJ4Iml8CO3eI7lQcZiwG9J6NpAXjZPZ5B3OsM9yeX0CSnyQZEAGYkpOxscBlgFYpL_E1zYWzaDqq-V05a3dcPAuU8C7RBXROYJ7p4OTtqWaVJ1Vr9Mx5pS_DeXAa5zOs--_APmKmby76PdxIWZEoiNdN-g23n9mX2vTTBvzHO8Oqua-DLfoXBH_YVYpBqYz7y6lUew7FXBxpicoxfX4gWcB2fuypL-fPyKi7QL_DuYu6pEZncvdgvXuVIOVTbC5EzfPZwPzkCiUkBG35_8tNCTDjKiNbk6k2x9ZbsRqB3m2H9m8Tieu7YDYE1evM61nCY1nkjMuI4v0r5yrEvLVBMXWar5NwOVLQhQ-t9mFRY4VpkMaORbrXVGKi8V3F9kFBccjcvcQfgauKEYQ-9ing1ZXTWIss10guFNhrgZ-NCWIta54LJNpo7WHqMGjHjuflYt6CKIqILRYQCaJ-Ccgb3-9mEOIDtTx-aDb2higmzNX2UrXsUqMdUS6KobpzbAxpbHtegBL1XTcBoqX1eLjKkgO_FTBH3J6SGehU3Rq-L1sM6sjiYaKtseEPj9YMBDjtu18E6wwotAaIXlmD21YEDK1BKBVAG8kWBZzywjFSMeEJnga_herfNzJ76CDQRuIrmgsI8m0ykeiQMgEF1hMvCrH5TeqbaxyOjtCJewPRfJ_BH5fpDMf_jNLZbTUSdWBYY4y78V_3sgOheAFE8OvyCVR6ksw4I9FPoY7ldSRdmhkIlYEIZGKlJhCdNXTVFnNrR4_Hn4nsKBI4F7C9hcF2Jc9Ax9BMkWw7cBzWSRI8JXQpUdHGyL9kksDMdXUFvAs8dOFQ4r8_t9weFWgNwBf8FzckswBuI3suGEp5jkFWWHYMsJ-5acSls2H5_M-iScdw_cXOOCVKq8CWb_1s-mdhLqKJ1EYrArH3OL5ffWf9XfgTD83Z29KEvQ_8rt-TfH2jxvvG6AkBwRVDifMoqc6GsiA&opi=122715837)Learn moreReplayLearn more