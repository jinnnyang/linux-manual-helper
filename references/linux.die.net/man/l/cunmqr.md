---
title: cunmqr(l) - Linux man page
source: "https://linux.die.net/man/l/cunmqr"
---

# cunmqr(l) - Linux man page

## Name

CUNMQR - overwrites the general complex M-by-N matrix C with SIDE = 'L' SIDE = 'R' TRANS = 'N'

## Synopsis

SUBROUTINE CUNMQR(

SIDE, TRANS, M, N, K, A, LDA, TAU, C, LDC, WORK, LWORK, INFO )

CHARACTER

SIDE, TRANS

INTEGER

INFO, K, LDA, LDC, LWORK, M, N

COMPLEX

A( LDA, * ), C( LDC, * ), TAU( * ), WORK( * )

## Purpose

CUNMQR overwrites the general complex M-by-N matrix C with TRANS = 'C': Q**H * C C * Q**H  
where Q is a complex unitary matrix defined as the product of k elementary reflectors  
Q = **H** (1) **H** (2) . . . **H** (k)  
as returned by CGEQRF. Q is of order M if SIDE = 'L' and of order N if SIDE = 'R'.

## Arguments

SIDE (input) CHARACTER*1

: = 'L': apply Q or Q**H from the Left;  
  = 'R': apply Q or Q**H from the Right.

TRANS (input) CHARACTER*1
: = 'N': No transpose, apply Q;  
  = 'C': Conjugate transpose, apply Q**H.

M (input) INTEGER
: The number of rows of the matrix C. M >= 0.

N (input) INTEGER
: The number of columns of the matrix C. N >= 0.

K (input) INTEGER
: The number of elementary reflectors whose product defines the matrix Q. If SIDE = 'L', M >= K >= 0; if SIDE = 'R', N >= K >= 0.

A (input) COMPLEX array, dimension (LDA,K)
: The i-th column must contain the vector which defines the elementary reflector **H** (i), for i = 1,2,...,k, as returned by CGEQRF in the first k columns of its array argument A. A is modified by the routine but restored on exit.

LDA (input) INTEGER
: The leading dimension of the array A. If SIDE = 'L', LDA >= max(1,M); if SIDE = 'R', LDA >= max(1,N).

TAU (input) COMPLEX array, dimension (K)
: **TAU** (i) must contain the scalar factor of the elementary reflector **H** (i), as returned by CGEQRF.

C (input/output) COMPLEX array, dimension (LDC,N)
: On entry, the M-by-N matrix C. On exit, C is overwritten by Q*C or Q**H*C or C*Q**H or C*Q.

LDC (input) INTEGER
: The leading dimension of the array C. LDC >= max(1,M).

WORK (workspace/output) COMPLEX array, dimension (MAX(1,LWORK))
: On exit, if INFO = 0, **WORK** (1) returns the optimal LWORK.

LWORK (input) INTEGER
: The dimension of the array WORK. If SIDE = 'L', LWORK >= max(1,N); if SIDE = 'R', LWORK >= max(1,M). For optimum performance LWORK >= N*NB if SIDE = 'L', and LWORK >= M*NB if SIDE = 'R', where NB is the optimal blocksize. If LWORK = -1, then a workspace query is assumed; the routine only calculates the optimal size of the WORK array, returns this value as the first entry of the WORK array, and no error message related to LWORK is issued by XERBLA.

INFO (output) INTEGER
: = 0: successful exit  
  < 0: if INFO = -i, the i-th argument had an illegal value

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVZ6o3vwc-6Jsd863FeicWgxUtcel5t6jsqvV5BGBGWQn7cK1oqqPKCvhyqWdaimBRLFt86CW-1-v2vegVNwgn3hoGjw7CAXYL3fNyQq1MjkqdzHqxCqtNWq8c1orxgRoDWijEyCpya5fcE29nm5uOcSPFtcf52IM4zShMIPXc7noHOcTzK-1uUpWvNnO2JUnWOlf2m93FH7lZJtpl9SFpm-Sv1jVxF92mx7WLfnBNdfbrzEsF1sPZwA9DoKmCdZkFZyvCjP86xWsuKDoXgcCn_so8L1LpksZbN_YHddwWAvFuRV5NCpYzWlyYz9dM0rbsWSVqWway_QMwOzrU2tXo9ze2qLVdYUYqgHEAhgn29nHVBA5tKCD5ftdkCZX5-zrqcinCzvY5q20XrsIsFQTVZyDF1JS7ukZJyy9a9GxfdlrZCHRpPYoI3Vmck8k34cUAKe2oyNqPrOZ3ix7K4KfYK5dcyRmiOBjCjzHdKQf51tH9uxjQlsggX7Whdc52-ETosi-S5dC4IiC19dOyqTtU-0Ey_btM372xgSk65o4WtWtzVpdoIJ2ZEhKi69gtRXqcG4Mj9ROr6qXZvim7QqCt2uWahRwjZ6797U010kTOB7xoSVmvFJ-9OIhUDE_TO5-kMcGeiV1fMgSLtKAWcbtKLra5EBoxEsj9vZsYwYrMiIE3FUDsIBq8NT1k3eK75ZWmyitUItD90MKqBayxPJRZZjcag0TNkcP-A8oe2s5w7uOnMNf2JzMEGFdNzxf8EUIs19GK0cRjLA-iIfuIex8sM770gRIbZqYrv30uH8Z38AqDNaEWC1Xy8gx624R4Lpfk4dzTOpOdq7DuQ3dqlX56Od7oS-8j0qAH-JBuHuOkFrZB2owNO9DMN_3zP15C82l4uxboTlIVs7vY5hTKDYeJB366dEoHd1IgyAakZTLNhgEKQ2N9XGqueHF_-fqY9VJHhAS5Hl0k0NVp4BKRroahAy5LXJT6JbDM6jQ6zkIy1FWrOMwatS4FfH7SwvrLfhWslvNRLXQPehw4wCZH62S-WqvpL2znM2vAbA6jMHc7tu4n5gqRHnOK81ix_KHA8y3e_cZAtwWuVbXyRlQk-q3pe3rkt_QTOpE88Ifc60QDguzGX7sLLnVGY3ac8WERDW6UHKF2YHMKcr2Y0KBDkJwA3Qzti1Z9jyUiTpRqGjcpbG5cD-7DD2PtZKG2SCUBK5wvGHgz2e2zELcYiydpjecAgx8N2cnBRlLBVfWUDgUunVgIn8C63ahA4FV060ou0GELygCWxyMquWQ7RDHn3Ahf2NeRGKOKYsK5_XaDthNlNVRg236iplE9dq_0zdv0koItqKRZlGKkgW77xmHTF5UfOSO29x89xvt0NXydnEoGnS4TCtKSPgZrlgRhGF03AD6tn_7QSpw5BwDg75Q6CtSjCuE31zWdus3_3N0NSKIWOcxosNbEihR-rhySSGfMgyWv7uTi6drz6Djmgl7sK7y9I6afKo4HYQIaLp4CdlhsIA89-3i6x0vrWA7l5P1_WzOGjkSkpGEyGP_xwyDoVAP3zTnuG7AnJ29tmEo0ajrhI3AXDfl5QzxWTegQr7Vp6Yvnyh0g1wYn1aVmn0Y4WDOQX9T8Sd2qtPsN6Os0rS6gdv_tp1lcBjh0cTbpOFJ0ijCx4RF_kd3y2MPhjEa5UWSml_qfFiaYLrQiTx8J6rPQ5ZaJbe2SkubX6mFr3cQz34OhRijtsCiVjBl_xXAHtAEm8LIXUhRhC8LfKWglLZE2HXCXAaGgVMO9VtyY4ZZe3I1u2lfpWyyow8b-98Mjly40MBzZqtL2GlEGqnvor_hBlxBaRfOZ6kYc12TNk4_yS-G_Lv6TkJEWKgCyXJwKBps39tkPmJEJhvpT6V8lUKMT5ND3h2q3axmZXUupp3XPmF68T66geKOnagWx9PczpgQ8BFnxM2xVWdfToL_QASc-PmheBn0O-5jLd0MmCY0wneRObmICzBcCP7XymXKkHJRG5sZqCIuSvxVX4pf3j0Uxngmn4mMEgDv-oTtEIiWqk_P6ys7wCDzgZVUiaY9-3hSb_7jufBaU8_JCSosC8RjAqGVh0yC1-EQffDJyXM9GwQzYianYpYGrYsWXEVn3CGbLf5T4wVvUZJEIDxOWunU2YSKdUyiQFBkk-NBacf8jNgywRcCW8HK1cMKOn5FBfPehVsOGAlENnH4pPnHVNfZ3OHNZ7Gr8tJcJJnUiXnvq9zrrtStwKS1Ka_PHTmQuGynJDvGK2vdh7vhn3vBok69orsOfpA0XRyoglxMx30_mC-SNk_B7sXqJLW5QHL3i-PVyxrQ-ODPPNkkx85GsUwJkdt2Y3RRlIVFGmYttOQcXGWQGe4mimuVzji7LSolJiy_LSKi2an2I-KvXkhYrO-_93TUkCPwWd6sde_XRPfSJQKs5oG9zBUFc6sauXe_UxYHXAWso7uL_Ikqpx-RAvv6NxzX69jvH_14Tb9OvKmdAZ1-tAGRsSqAzLx9gY5w0bFXBE_Jm2KoL3xPhUxFaSES3RJSWmjfCtKrHQ4lq-UsfHzozbZUzFOyq3P5v8x-Up2Rev2MhMandMvpAfndiUJ1u3nqiJ5BqXdkvsVZkzGnY&opi=122715837)Learn moreReplayLearn more