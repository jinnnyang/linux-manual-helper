---
title: clarcm(l) - Linux man page
source: "https://linux.die.net/man/l/clarcm"
---

# clarcm(l) - Linux man page

## Name

CLARCM - performs a very simple matrix-matrix multiplication

## Synopsis

SUBROUTINE CLARCM(

M, N, A, LDA, B, LDB, C, LDC, RWORK )

INTEGER

LDA, LDB, LDC, M, N

REAL

A( LDA, * ), RWORK( * )

COMPLEX

B( LDB, * ), C( LDC, * )

## Purpose

CLARCM performs a very simple matrix-matrix multiplication: C := A * B,  
where A is M by M and real; B is M by N and complex;  
C is M by N and complex.

## Arguments

M (input) INTEGER

: The number of rows of the matrix A and of the matrix C. M >= 0.

N (input) INTEGER
: The number of columns and rows of the matrix B and the number of columns of the matrix C. N >= 0.

A (input) REAL array, dimension (LDA, M)
: A contains the M by M matrix A.

LDA (input) INTEGER
: The leading dimension of the array A. LDA >=max(1,M).

B (input) REAL array, dimension (LDB, N)
: B contains the M by N matrix B.

LDB (input) INTEGER
: The leading dimension of the array B. LDB >=max(1,M).

C (input) COMPLEX array, dimension (LDC, N)
: C contains the M by N matrix C.

LDC (input) INTEGER
: The leading dimension of the array C. LDC >=max(1,M).

RWORK (workspace) REAL array, dimension (2*M*N)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWu8bRwVvX5XHb4Ak4yuF-0VvL_tXhjtlehMfRLxXdP_n1lXBJePuGSPIJtJCJvS-kmEozhaswBzXQXzEXB_M_kDXYEyNI4SLTq7v1x2wHb1z-7FJ1L70sCM7WmfXnbK_Lua7w82Sg7jtMKIekBbny_ZGUN9sfeC-8YcPPmq1paSFomVp_cd1Ny8jzV8jUBBTWHnEEvNr8UArzwsGO7wJ2yeu_m1g4__hFqOWubEeUUYgT8IJe5QCzEutdw0Qrn9Mw6_AujzmKRJ4hVvFD0S1YFxKhxQpiXjNg-yCNuqQbN7gVKepsXL-lM0R3gtM0KFTMA817tjXXN-j49c4XSsmgXW4WGaz1ikroZpTpfqfh24aRX5U7j6gBf5ayHqLVHhxFaz6N7-sIY8cf77m9WGJMDsGAycfn2DJsMciyJ_Pf1ddWTOEzelI2o1zavk2gH4PXq46iFhvPYQtWFbRcivn3BhvNZwSeOrixYpH5kWmA6pBMDn-E4FnaIcqopoKI2z18PRcwgTgghk7fBw7jumJ-0cTpY7dfpem5VeOhEYAh4O_8kByM6dmbSRwyFBQST5-V3sAdZZUVYVIkbayvksRe3cf1JTdozWt0ledPt70zP-gMI32geYt9IjhJIiTBN0Td2-M1DDDVHJuwiIIiAGgapczFzPxziAYI40CPPOuBwiAoqpMFU1xTd6sZJHPvXnWzK9A474VDPGcXaoWhjYq7twgV8jyXTeXolLPDrcyoCexpb6u-tReAzFv4jDtY25-bUUQTaA-piBghwg68xcusW8ohA0X9cdugQ-Z9F2_OjrBXiMnEvBlLFH-AOo8QekIuAHgOXApAIfvDctSD8_TKBTmcsqERnHfnsmYZ7PVkPgwCECE6rx3afEhHiLUIMa0F8w5r4SK56m7jvDH05A42miMACi68MnlGWrMBK61jB-arFHB7OI_-plQbQ-GlvYaadsWgi74MXBkxYvQ1CejJGR54UrWdUALJ9uhB6U72nUIOFv6llb8ZD-yqSr2ETG1C5X3Fd0Si-NHpcrKuG6TJQio7bNh2aowJAENJ4YO7VzojV9K_TId7tAxGnaG2YQfYvKsct6LuiIhYpmvNRtPf43nSIdNrByyiEum6mTrXKowhuqPLmRn4nY9psbZ6-AT9iPHlpbHMwBunDUYUfvnTIZTMKbzbOSWpRTohCOR569YMOG-wutWzJ-z25CuUQrHjB4nQ2F-EG5dkRAGiN9hqNe7JXVMlGg-Rw3CfTF-pr4MIbEbJa2R2zOrKPLPC_vC-w3r9B6iuutf0gyzRs4-JlxWc2bzPPoX-8H4ayYHw7kUABVuiIWuIpKar_1M-EgT_icdgRyQnzaaokzajhF4drPd7gyH4_QEN_lfEarl9fCbT69VS7ytzDwrxi-cBJWVZMbaHu8Bq_UzSA-RedH5V1oIjh84snDMjLQ0QA91KDqBcvp2XjdHQlHArGYUiQsl_qNtAnClNwTh9_sjR-35Vbqz3b1z7WLNWVHJGkmkt5_2E8VvreIz6GS5jFRJDESWUrjAmYnxLfdLSfkPMVZJsdimf_zNKXW2Zn3VBNmNVbA0w1Qu7v7M98_nJxvctwBh84-4emmYKZ79q5EGtWjo1SY1Q4r6jm3zTLja-jee7YFQN9xkqFJjIkDxN3Viy8RBVUYAO5-WYvLMIHTioaAltlSR_8NEy1XgrBoHCFtuMc-FzVz7jWVQJ0UdtCTIoOg5vlt_-LXweuFp7sLiJUt_EcAGBb3NpzX3snDsft1sMmxAqntwEYuwu9b1_T3mx2WUy--QPOLNBc-rli4FueTyM4m0BkJuduhnrjwngwYQynunyhlgGoxf2yrLyKyiRJKIu1VaLvdcIgXOPMKqcPpS6DtKEMwJXgFqHplw-DuWnjmqZ4DTpS95aW0EChGStwb19KbfYnOHEUxo4zjAWK4FON4UfXRmnJUWY9YECbvjebZRKOA4WaM2Z-a_t3dKZUENGawCtP01UUE1WjT0R6l3RPV8b21pvLDQkz28KQimsNqSP3AQdQFOMW41rWUFXg5rGpC1oXtk--iCivSdmiwWCPkGNge4sts6rVykVn6yBsD1jdb0qla12X2O-UchgcxzABpbYY4OTldrCmU0DR7On0Bg4KzQf4TlpNn6r9kLsAv92wQhEYePxPxheToSev_kdtRxlM2IzlweA9RGnD4L_UwgmXyeTLXdjQIII4EA4j1gKJVhBmHqIMFt7vqRuJK3mzaYmF2_fJ5yT2sS1m9Fd59YLYFmiZWD6PyUWAb3y4tM7K4iPOZ8VstelOgvZj_erTj2PlzY96hC0l6WzBaksD4j62tP_axtYRnfakV-IGNpVSwCayQ7xxER-g41OnuFoGVeG5-gJiNSOwKgdG0Fxft7_cnpO5KJIGCqlbphThvfzjSUwnihMisBSYaYk6jkI3tj2MLwgfU7QIbGG2wT-TP5w9xVQ82Z1mk7U0OrWlvrEkZMCURg05J-JTFxa299lhg2LcHhS1X1hjEmxESckMxJtiVtD0NfjuGM9kWwQJoPQwGcU&opi=122715837)Learn moreReplayLearn more