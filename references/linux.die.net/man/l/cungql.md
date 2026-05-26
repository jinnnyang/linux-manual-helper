---
title: cungql(l) - Linux man page
source: "https://linux.die.net/man/l/cungql"
---

# cungql(l) - Linux man page

## Name

CUNGQL - generates an M-by-N complex matrix Q with orthonormal columns,

## Synopsis

SUBROUTINE CUNGQL(

M, N, K, A, LDA, TAU, WORK, LWORK, INFO )

INTEGER

INFO, K, LDA, LWORK, M, N

COMPLEX

A( LDA, * ), TAU( * ), WORK( * )

## Purpose

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWgW4cesomVGceuU4iUgEnm4bf_us7OXJ_ks1zQLzc1Fac3hKmbOkoIYH1AQSfVYgHF9ddAEvWH7PICvfkFuSg2js1kUtIFKkF5Y--STBWUkmmHEuMgdQhh9RaIRsZmqmuz06v_XDw17HfgVxoZDzDYyXTJWT0yUKY9Hp06oKKhtReJ7EUn5VNBYDws1Vj791e_oC0yO3N4vDxzNZ3Q2_sD_SaW5hHtvv7lnHtjFZQA13N4g9LeKbI7I-yIyIy5f3g2PukBRiaE7iIR1TVtayJgnZXZcI5HHpHRJhRuEbh3Gn8whAx_tv39P-dgP_yAdmUGxT-ALOIhGbLNv1tWgvYSMIPySJs86Q4TaSUwhMmxdp-UNHZagWotdSNTT0CPEyt8a5aYTT0Hhkr5HSJlRkx7xcN79YJ6xBjZB_52ngWCNUJR_mXlLcFKTAKJAr7lCqtaTG7X12fbvtF3XJ66krDfhyTIrNE5pRN-kNrUWZLQSL7EEFKqZn86zLlGJk1gmZ7Vn4qGAjzzJUSE1hCIsJDXfNdiGQQClUCzA-fvNv-djmZm_SNLLx8VRyU2UZ9iMaF-yGenLVoLanwXhbXHHbCcgqi-_3tZbC74tHb4GfN11PhQxuk5wmlhrXgLnOosX2BxrcF3A9SFcQM5JxZXXFHFSmhWXtbF6psZcxl1-wbJ5V8HMoJ_drHU9izeVyDaeorF6_UAIP3g8uyfOAc2N1ESC9UlQxUJep7LYQsQRFPsJ1EBSa37HV4HYZYeRttW-cr6YuLyZndpUa241uxD9kuALBvbZOlON-e5ME1WeB1yRvWfy_FIqeHM0KAfbuGlzzAOosZXOP_mi9m6OE0iKl8w7gQGVLbkOEjMjHBjKnK_PtD6c2rZUK--pcQyJsR4r6m-cUEZRPnZuqlH_pHl1IrdWMBB5lbkzKBoziyXuFD8f9KIQDTwKoJi-mAydBgbnWOTEFfOYeedTkQgZo4bHX114wnLp-NoZ_3VbF5Yy4AvCzgRIbfbC7-YmWZaVjyDx433_mYbIUbpv2Pi3PBwO1lNT56mgiZnkv05_jiL9VJTM2bGjVnGhC_clgaAZSTYbsjOkLT6qud_paO8sKsA0GPxtrxJL0-9NpWrNFmzKhD4g8oQ8XCRG1xqhTeG8DCXgN-RjliVg1VSwaA6unV_lGeIwqtlXMJfh1e0SKRvOC-IPlNWbb5gEd1O8Liv-jRk96RtCp7NQYwkDrBMyvAm1QPQBJckz_VSxNrYnp9wKTS9YzxE--1_1fr4o7eUNSD5P3_oqAYyhSrQ7g-RWSFbj57KgpDWL1QZOUoZWEslbA4Hy7fhj_SbW_HU5gGN7FbI4XN2B8SJZDxK6q-n93K33ULIfSPkrWRTBXxDbgahSeAu6IiHkqKwlxuHW3gRFTHw5fgL0OKxmEacyd8J43Ba_DDphdZCkoB1_DHlfCZvJwl6FcyaQ1kgToWB-XHCqyx9PC3WEXFFI-j2tpJAysMTNwsc44RxsriQu2koyfdh2EGSfyQrYC8Hp0REIPDFQ5rIl1mLxpbX6QTFRVKDnTIh6ZhGf_F6LkDX_VUqZ8JcUwjdu_yW5tmSLtJsgi8JiIMS8xDTmxaMONzmFY5XSF34EWCdyzADAyD2PMxwkon48C1-kvwiqcBjVpUkf7BPwru-8hmkUexS98CLDeGKjIv3JbtOUjPDvSAWr1Kt40t5skH8OYX5UY9-6HUQ2uVBqX-jdYmfqcRqCUHPfxg9T8DXQSGvA2eHww4WllqaHBhBBEB3o58WkzbQYDdrDBaCAJrzJ1QMQjGy5JfjDXt4aHdKkxEWHEnDKlpvxbCgaUKX9sRlbExZaqxyL1ebz_GvqClhoVQsL3O6KRbfCrnRpWhlhrcHAF5V9Hgxe2UpG3y_nVkF8ZjypPeot5Z3JpbzQsiYUY48pDM7p3yiqjKk_9_w4CUp9T9iCbcnhMH9tVrq6sNAkuWmnAidxs4jE2WMYXZvLCNf_EVIIu5fo4m8O0mKxJmY4G3biRPVSDNcs3rJd2bO8gA1GyiSkOA7wo1QsTpR_43d30SUyYNNwNRSnJ9xSNRLIc47gubiEzM4oz5P813yZhRgkguiFUyKO4YKC9zutxLcUEspDlhqdX3xHlkGiMXcgfdpyPHitHdp3-HbNwYhALBU3j5jotcBWWnw4gjlQc0vO8KNnc6AJ9SWbsVXhVr7W8a1Ci1HAJO3w5-uBTiFLZE8P_DmQYcfuYaqOVJBiCApTf1hDKqNAQa1KqplgYsw5tPMmIqEjYor2Vo1QpAZi1zfsqQNh5NPFlBskSJIs1U1gAhOgcBg7xiRgzfPQXk7vJ_YExKr5gUEp-RLsF7S5Ie7__yUzy6kztJ-M7eVcVhBTcQ7RMjziH8n10JMk54ijCISpSIT73BzV4l8ocahm4izUisC9vxqMLz2QJepYqIwkWwD76T-_rLnQzAOEaj7xgviZfbYOAgQHpGn6JDcYYhqUmnuPdIkwbIYAlcaIqgbCX2IXz6miTXqY7GC4npIQOw6akVznyC7MWas9M0yavMbnk9t_3GkTvgx8sQolpSlgZEUTVc&opi=122715837)Learn moreReplayLearn more

CUNGQL generates an M-by-N complex matrix Q with orthonormal columns, which is defined as the last N columns of a product of K elementary reflectors of order M  
Q = **H** (k) . . . **H** (2) **H** (1)  
as returned by CGEQLF.

## Arguments

M (input) INTEGER

: The number of rows of the matrix Q. M >= 0.

N (input) INTEGER
: The number of columns of the matrix Q. M >= N >= 0.

K (input) INTEGER
: The number of elementary reflectors whose product defines the matrix Q. N >= K >= 0.

A (input/output) COMPLEX array, dimension (LDA,N)
: On entry, the (n-k+i)-th column must contain the vector which defines the elementary reflector **H** (i), for i = 1,2,...,k, as returned by CGEQLF in the last k columns of its array argument A. On exit, the M-by-N matrix Q.

LDA (input) INTEGER
: The first dimension of the array A. LDA >= max(1,M).

TAU (input) COMPLEX array, dimension (K)
: **TAU** (i) must contain the scalar factor of the elementary reflector **H** (i), as returned by CGEQLF.

WORK (workspace/output) COMPLEX array, dimension (MAX(1,LWORK))
: On exit, if INFO = 0, **WORK** (1) returns the optimal LWORK.

LWORK (input) INTEGER
: The dimension of the array WORK. LWORK >= max(1,N). For optimum performance LWORK >= N*NB, where NB is the optimal blocksize. If LWORK = -1, then a workspace query is assumed; the routine only calculates the optimal size of the WORK array, returns this value as the first entry of the WORK array, and no error message related to LWORK is issued by XERBLA.

INFO (output) INTEGER
: = 0: successful exit  
  < 0: if INFO = -i, the i-th argument has an illegal value