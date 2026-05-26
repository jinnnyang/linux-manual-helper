---
title: zgeql2(l) - Linux man page
source: "https://linux.die.net/man/l/zgeql2"
---

# zgeql2(l) - Linux man page

## Name

ZGEQL2 - computes a QL factorization of a complex m by n matrix A

## Synopsis

SUBROUTINE ZGEQL2(

M, N, A, LDA, TAU, WORK, INFO )

INTEGER

INFO, LDA, M, N

COMPLEX*16

A( LDA, * ), TAU( * ), WORK( * )

## Purpose

ZGEQL2 computes a QL factorization of a complex m by n matrix A: A = Q * L.

## Arguments

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUIrqJZphGnOcDOo5GFaLwi-ea6JrMmKUbCOutDJB9tuC2lGpg8ZQRVt-mvv_MAVZe__3xLvGqZFvX0alRSMoNx-xYqV8FJw7mcjqSaulAJgfbooml5NAv7kSIQkCtvBiKrH8AUMtUtGdJqu0zXK0xszASNVFEE-mfHRYsYAjaOdkpZ5JqK8yc2IHtBMlTlswq7KbLAfbeZ-eKuuoRR5ESn7znfEaLEnIbXxwf02uWxXkBSPtvtPl6EbYN_9VYL8hRLmR50J6-kpxVN-IDz7hW3M6tluVh6ALY0bXIayys_dR6-Le_TG9Cyb8vbA3D0EXwxQIWm0T_TmslfvtWqCudSLhqF4vdVZvsvHRTgeTStKDHVDd-RBkqhYipRcWu0eF62SglLgXWyyo-7j3fs-EoYLDM_lx_dUC8uPZ4eVtU78BdBP0yE0ize-rjcngOC8FodW4jbbqMGv7fDxx_cRe1BeraiPbwTAibBU3vk3VIKSYF1oxxPeuJmq65TbH2DcR2P-VG7Yt1yb0ZpZnScM053RVUpta19ipsiqakKbu554u1M8XqYFzE4Fbwq0epH6fOg-y9x8d7GUJfaZSuDliuggmtUvhecy1A3k9mXgHOUfVhk7uk6K1eRg8QTehr3LMwMZHfcUQ0xd2iQCr08oyCPnYi9ASu1SnESOuFocRToetg2DxMCzBVxdTFm3nrrbduJJ_txlF-C7aPCGkgGzYlPyXpS8x5XFwXLMGaBztwZ3mucm8urdczLclyYIHr0HTd_CE0J34IA0CY7jqfoV4BZCYgvLh_VriKvxCxvr3WVzVMAxwZbHdm4RHS9tkEe47KuTiju-7XB0ZaFrWiYU34ECpFNGTR5xgQxdkP9ZyDiXELr9xfTP2HZy9UZSKtgl5TDoF6DJgK-MXpnOVHhNsAHAxaBsvTcxE_xOPMhsS_L8gZuDYnc27RYrcpRYA0efa84nuCb0-qLIIaQ3fzpTJojOVO3QEF7xAqaMxr3QSGsRdGya-YxMcoQZ6mnciMF5w27O21Z-gNinIJ2knQTeqxQk_riyDSxyKxvONuQrQIjkjC0EPFloPt_UEhi7h1SmbSR1nqA4UEnsg2HuH9KlIg2KOoJZu1lQWstmKKb1Dm9IGaI0XTe14hnZNHnL7jAGqr05Sw3XzdhGW1p3DFrAPWwpoAd3dRppQfoKVdJuS9e04xvxQdxH6RhiB_Nbhy7WarwWsMVUx9r1304U2AO5NF0ykLHZsgQcoAgeq-slQKbAclOx3_7GlD8IayxX-yCAyTMwmx3zGydigvtSLWsy8Z5aNQenVa2ldbXImdWFIpEJ0GOFE6-jy6iNIS1Yg4xoBO3cf4zUvk3gtTE0vu_dbhWZlxZ2iQQa3P21LY3jWjhQ0Mf2fQugyIluLMLPloHUSmeWVKzvQ5UPDUsQs3MdSnd3zX7q5cJlyYj81Sj44qpziH80w0tobgMhtY2A60bjAG94cJYgU0n3IfEwvUgMHiUsFKOz5FNWog5HooI2ufG__NVlNJ-PZgY1eMt9gzPIdqRmC7OR5QT1SWdz0-srUaKR-DB3zM48c3jpc_z1aWzTiYRUz3B1tvVjBei5tPWZ_pABtFB2ucGm7PcFD_V_TTSwFmVQa3dX2-u2x09Qmq-dIPUr61FZkhWSidAZbP0JQV-vfLrr-u5eZc0vHVXxdkQsmTYYrFfBIMvobZCFNjGyp5WSPpKgUeqUe-n7czaBf8KlmuPrJtjFZvQgy993hRrWrwzl49lJSD0BXvaj9bRmhL7WE9dx8OxxC7PKh3xqz_FdXwWlpcGNWlPUhro85FbRkSCRRkS3beFd7gY7trRqTFmhT8vQiSr8sFlw_bmwGTIEgiYY4vnWl6RVNbtn_yPo-1M4ZMPy9R8orXY2rxJ99zEsrBcYB3gWp1CvF-5uy-B-GM4HhT9GaqjwNvUyGXcQB5YGITgZFjAimDukNQM8A_qAvQlj2NgssRfT-ZzCNeOHpXja8hLxbn4m-8dAkgkvTgFFhfqc34LpTDSZt1KHUPZ02FQ_qu2R078bIO63WeyGwwBNLcu1QQ9uWdzC18BFOByIzrc3cWec4sG8R-uKOHZj54NOy5lcQXEscXDkUeOtbYz2iiaLrkC7xGnJ-UwuDYJEoZcXY4jC0jrnx0MyX2wEFjNJDfM83eyH_FCxnTT51N5sMZIiraeAsmbwBA7YnATEzzSnRK8HLJFXi5F4vdIVMwGjwvLVDcX5cc9MsxHbB6THm3J2zJDKn3NCVp_amLTH839nUyr9sWhAA2DsExhw6XnHbPdkUfVHcoQPkt7LaAlDlhDBPtkK4lUE8BTEvXEKheC7xAJM4yvf_88kNyDBzWbyADmTTSyiUZE5Ybq8vUbMSjNKWhtIhw_Zv_sRvel-j7ki8rqrO4YyXKuqKtfX49CsA-MXsr0FdNJdd-LA6jHnl7olp9PJTdZ_8bKu6n-ZXlso84VkxIUVTn5U3q_ZxPwgx4IgCT1Z3CDzclyhLSPKMDHTFhtavxUk77kFilw3JVhWaRYO-Ce0M74EcwPfsxSn3baM9fO5g&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSObKVCKzJ8uYDrnCsjanHXJN9CenwLtFKnoH27EIBeUqmPjlSsrQKWF9HHzXtJYMzmbWk0q13QFmlw9DLipJdZlkb2Zg)

M (input) INTEGER

: The number of rows of the matrix A. M >= 0.

N (input) INTEGER
: The number of columns of the matrix A. N >= 0.

A (input/output) COMPLEX*16 array, dimension (LDA,N)
: On entry, the m by n matrix A. On exit, if m >= n, the lower triangle of the subarray A(m-n+1:m,1:n) contains the n by n lower triangular matrix L; if m <= n, the elements on and below the (n-m)-th superdiagonal contain the m by n lower trapezoidal matrix L; the remaining elements, with the array TAU, represent the unitary matrix Q as a product of elementary reflectors (see Further Details). LDA (input) INTEGER The leading dimension of the array A. LDA >= max(1,M).

TAU (output) COMPLEX*16 array, dimension (min(M,N))
: The scalar factors of the elementary reflectors (see Further Details).

WORK (workspace) COMPLEX*16 array, dimension (N)
INFO (output) INTEGER
: = 0: successful exit  
  < 0: if INFO = -i, the i-th argument had an illegal value

## Further Details

The matrix Q is represented as a product of elementary reflectors Q = **H** (k) . . . **H** (2) **H** (1), where k = min(m,n).  
Each **H** (i) has the form  
**H** (i) = I - tau * v * v'  
where tau is a complex scalar, and v is a complex vector with v(m-k+i+1:m) = 0 and v(m-k+i) = 1; v(1:m-k+i-1) is stored on exit in A(1:m-k+i-1,n-k+i), and tau in **TAU** (i).