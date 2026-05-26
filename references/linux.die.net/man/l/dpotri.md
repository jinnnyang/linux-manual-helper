---
title: dpotri(l) - Linux man page
source: "https://linux.die.net/man/l/dpotri"
---

# dpotri(l) - Linux man page

## Name

DPOTRI - computes the inverse of a real symmetric positive definite matrix A using the Cholesky factorization A = U**T*U or A = L*L**T computed by DPOTRF

## Synopsis

SUBROUTINE DPOTRI(

UPLO, N, A, LDA, INFO )

CHARACTER

UPLO

INTEGER

INFO, LDA, N

DOUBLE

PRECISION A( LDA, * )

## Purpose

DPOTRI computes the inverse of a real symmetric positive definite matrix A using the Cholesky factorization A = U**T*U or A = L*L**T computed by DPOTRF.

## Arguments

UPLO (input) CHARACTER*1

: = 'U': Upper triangle of A is stored;  
  = 'L': Lower triangle of A is stored.

N (input) INTEGER
: The order of the matrix A. N >= 0.

A (input/output) DOUBLE PRECISION array, dimension (LDA,N)
: On entry, the triangular factor U or L from the Cholesky factorization A = U**T*U or A = L*L**T, as computed by DPOTRF. On exit, the upper or lower triangle of the (symmetric) inverse of A, overwriting the input factor U or L.

LDA (input) INTEGER
: The leading dimension of the array A. LDA >= max(1,N).

INFO (output) INTEGER
: = 0: successful exit  
  < 0: if INFO = -i, the i-th argument had an illegal value  
  > 0: if INFO = i, the (i,i) element of the factor U or L is zero, and the inverse could not be computed.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUb2dw8DOLjNCWthH79URnbzFz7TJHUJqhNZgqtlR0Zuko9yB-ZKhcfE9f8iwE6CfFg7VKXMkDa1DwcG3bHerSM6wn3uxx8UTOasVcaqVlhzjT0AIBcnqmNFFKvJBTgGL0fCSdxZ1oD05JdNXyzFuVRGpkTBFI0x3TYvI4llW2QyChYoI35x2cGbHR_0-1adZw-M5PFGKPPWrD-9ZHCX-gOaFqBNy_p_GJtSlcYcywJO3ufzugUhel09GoKJ6J2mu2Ts3BlA39gBzZsrf0OfVW_P1lB1p5Ke8l5RXLywzd_VNxF8aGuGJpW3ZXc2hCCSHyQ5i6TCHo6xCUDV0_JbmIIKIAZReVQvggRuRN6tX_dM6dh77tzNgnP2KXFUc0ZpHxYJMoO3Y16rB1eMk8KiHcZiSHWW2leZHQ-dArmfl8ZpJc0jlo7uxgFd3zKPWYYj_kQqXV7O_aFViFMZBxHP3WCneU30EcrEqVfIyPNf6BN-E1eArliqeUwSCepbp7HjX7zHR_FfiGXV2P2s9SQHJKQNigX1kl2f-o6dHSci5JEuddad-uXaicItKjv9O3OkNvOTHtX3fsaen6n4QODff7T8c_kIu_mvHNWd_Urxse2FQ85ibj1xOb_KInMtSquQrnXWSAXV82GGxikD-uPl0k8_Mhq1efPHzZernxAg794e1LRnp-5MbpaIH2KNmx2lsmbFeQPYV18pD3tornsFwb5aJ6mww5gxtVpzq6ESO1Pz5vYsPim_vCJpklL3Z2-P0bPPYi9UIgdZIK9wKURQSuURKKwZESSY0uar2nGSdZXyFhrp5IWYojwNo5XGNcIEi29gRSHMtRrqu_QU2w78Q2iQRVlFOhncNeIR29Kc_AMwTxVBcMWouleTTZYvGJ2q3O9QRSxA11QqH3NlAxFPwg-VobOff7GOr8oCNq6KXYclj2My8hGtrQGTSC64R6msmrHFBUvA6vedKrESgWH6S87wHchOZUjdYkccu-r8nL4iD84csuEVxy6CDCaEC8_mEQpS4KO9HB3OvDDEgFAn8AGBXQSjbD6wRxK5ZJNGnUY6nUIZWJqtHZ6J7JCxgX-ZMvx2_C57ZJy7V0P4JaKeqFdgZjRRB1GysWr8LK-aPmZs7ylVq7vk8EKVRA1cwYI_1Tx_vJs3TDVwbxuDAU7u5PgiGQd7wkN9es8Tm6zEp8AXu0GW21P8pMrqP4-j17ZYT4lyhbrW7hogV5uusFRB7XgWiGaU8td-pkD6-hpuqJCKUsZrg8auxv3500A8rvRhfYuCxOdWFC1Zy163Ads6giEYSniR5xsiTrmDFnUWPNts78VQzsCE0TWLf1m-1nuws0_E0bsKfWEjYAHMwmqBi-CE4QpjSLBC3sCJIJ8UWKqJO4S9zKqef5N-N1Jrk6-h0rYUjdwFXNuHrhBHHW3eEg2p5wMifxU3ifnH1jAE9UOB3D7UylUSAcTq2pRNTjkpO7hqDSdk8kzok99eVOdFxHt7-pEWLjTtXdDVfELeW2gHetMfrmfJEVXh7ihk0BwFRELEyk_5ZdAV4cuHomAy5hq08oFpFaFF7Q8D2QEBUZpa1Bnygogyuh7ob0Hs034tZIlGNgGHiWcjczhYvw_xItX9BJGe0hEHQ1FL31-AlQI49uO46P3jJud_UU0D_iRlri24TB8gjVhaColjT3kOe7ARQMl1VCYvzP9UjZGyE_6vhCVroP6UbTsAlFPgaUOCNb8txbLl-rzawpSrxI6Nl0Nv60RB2OSSzMGiwuOaW3V5s5pi88bK_XhvVnMjHmEUdCF5bMpZYqvOzEM-fdQvb2sa1je27-IAKvYWIKe6Qs8vE1Rt6HvnwRmZbPxUV1JCusTEfxftbffW-ywOyJ0uvtVwlYa-sou4MQvNgccCt0_PN6jYJwN1vkgv9XepkAotrmkZovfalrBZXorHpl4z1W-AEA9PVX9fKwt4YUPxvBEOnl1wJKGXuGbiJDLVF3a42xxawyQiEDnpiapH-YcDTRhp9wLT3yrfDnCGME9IJm2hCHg9usbxvMdg5DJhryQqaFX1anxPlFRJinHokHjGTU1fUK8yZYAi5e_x0UXIXNcvlTgkjymFf7FhJFA8ISfNowJ4rZ695ULJxPNbq6ksOsDKBxUKNM7u7xWqPpYn7G_PYyhIVbRhuadW8bXw4zXG-NwqRfM8sl683pDJXUj_bnMFUxeau7AgTg63WqItF4qB1MweBIZfvX5jU-cfu7c4f7nmmLHzHuAGRcGPC-0sy5bg2RrdqUClCzPZ6eDzSEiYQQVNhQ6qun7fwds58DUexyyLK5f2J5TGne3KnFzlC_5NKJVnda5SotYAw1Sb1S6U6N2eAB-cCVD_QpLVruuHfp2er-L5kUECMsKmJaY9xVJxYrO4_w4zA5VaZ4M-CL_s5gYZc10GOt8SVw6K-4wR6NvJEJdE_lOyH_5d_VdImcx4L1lEdCOnfOO2mlVOXc1DobENfd1Ga210EHpVrWUzUJHvBo&opi=122715837)Learn moreReplayLearn more