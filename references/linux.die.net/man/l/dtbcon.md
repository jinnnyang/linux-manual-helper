---
title: dtbcon(l) - Linux man page
source: "https://linux.die.net/man/l/dtbcon"
---

# dtbcon(l) - Linux man page

## Name

DTBCON - estimates the reciprocal of the condition number of a triangular band matrix A, in either the 1-norm or the infinity-norm

## Synopsis

SUBROUTINE DTBCON(

NORM, UPLO, DIAG, N, KD, AB, LDAB, RCOND, WORK, IWORK, INFO )

CHARACTER

DIAG, NORM, UPLO

INTEGER

INFO, KD, LDAB, N

DOUBLE

PRECISION RCOND

INTEGER

IWORK( * )

DOUBLE

PRECISION AB( LDAB, * ), WORK( * )

## Purpose

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-C3-DRK5t2WKsF2r4ECooyRaF55PGA1S7aGavdAsz341QNoj6ZH7xrE7G0qoA-lt79ZAsly31gcr3MP8O8QoPbSwUpu-W38ehQrjHOIMZ7tQcKtubc)[![Advertisement](https://s0.2mdn.net/simgad/11588681080330171169)](https://ad.doubleclick.net/pcs/click?xai=AKAOjstX_zk85Soj1f-qvq1YhDicQhBoe6Z78IHo2Mj6cb7yYgStzq4KSclj6_25uBDicO8QfBoeFc61Fd0pt-145-GA5E69QCw0TQ33yrqhEhwqgWTGWMmgGb5Oc2NBiBDXkRPSmb8fF8Sg0YEGFSsiEgjmSE1s-j9fj8_MOmzuqHufl02IC8WR-ywOzeDSqcmDrYHUKvGWbXfJvifQkRU0hNM_hDJ5IRZfnlRgciTQ03wEYDW4R3ycJOn1VtXWm_zQZcrxHnNXOeQ6J4xFKR7d_36T8_f74lLEcuXR0ly_nCzCQWRQFLbr_9AxFFdBzoEo5Ep7GMhTD3XMCn0tmPT_Oe_RpuyaOwzrUOJh3Y8WJ82kF66TJq4JOrO32RQ7JIdjSacAye96Ub13n3H6turS0GTm1ASGpOXoHO6EF1Ep6N4_vkidL5gmT9s2MPeTUx2hY_Pbiq0eifa-lzhhe1n8BIVKx3ygTFnjmyrRvBHCK7C98u6tEbf_F_4v26bsZ-cvKw-NWDyp1jOPdchSQ6S9WMENydOygHug67lzoFRkqCYP21QQd-_uiJLSdmkhTHyv4YobrUVrvwM1Q6eYjg-nd6CjvkOQgywonfL8PEO74R11MzRgI-xGALKfB5emEjBrAbjugIYO9_iiHr0qsJxum0g6obh_O6Jf7gUy3ZmWiyWv78mv_OOvdlkC4xjSP_9Qn45McXmJRthZ-PtidBMCvlfJ1Koc7Phd6R_Zi8PIzDwRkiCvo7kK60OI6CwXv8GbaXeeAwGZ7fE0_fy7-IHwRbBr20XATyDRgmzE-0OB4rUurEAPSVMLsYc-XMuQ_dVKSASwYzPsEuhnib964upCFzTKy9FAUma2IGDhOcbJQt_8Zx2-cajPO_ZyCaO4eKzZJ2OVXkXjxYArZTvc04teZBwRoM4CcfcrSJ8aaI8J-YSngF0h7try0FK0awfbtW4Bov3P_1t7YaA2GDR2YCaQa2UjtQdli8YDbltZPiLRMDjRXmG1Zt6jAB1Q_b366d36C4GTMl695m3ubTiNQOvFRrL2awwU9V2JjiAXn0Z1CSzgF-WIgbXa-rlo1Vl1mlkBL7IgyHIbtsn1o9tCVtkUGomHfXIHaJPmkh6SEJSJjthFeaN_fcVKdYrAJclwF0CVNYwKPQl0po513oVTQdFYVznSlubD-vEopxwkP7nSa7QVHR9xO-dcraGzbEUgHi1XTqmj1WQ2ena5UfvmYOzqiIKgTW3YxmCOYhmhITXXYCOzzdjtvG-HVQamd-gopkofPJ5ODMPtt1rSk43zsRcQgOKMRbZLikc3ijiX-qIdrNLrnms4JACsphw2VMxf1jttdgJc2my41BLn6ci9RUsAdlekyCtW03vanKS96p-WUjT2GMnKKnWqBwpxUXvbDnW2DE20xKmVCiaaqREjKsoT9yAtY-tm_DOGCgX8DS7ltzVXPl24l5UlnXGMRrSnDU0lS3K-6IMTu_lD7D7nY18pubyz-73pIyaDFjddI0qlDPhbro1fk06ZUsrGTwUAkwYEoGDfZYqBtisG9C6BnQ29uX4g6n0c-xkcr865EeER_Kjnr6k0qs5PSy5h3uwSWJki9kpKYRLe14DQSljuyZgqNRrYXTg61i6pJNsDzPxf9PjDZsPqxCm4N3PH-2z1HwuwA_fZlHKoGTh0ihSi4Hd5jdjrcdqUudau8N240pczq7fwWM2U&sai=AMfl-YQXYhTqAn0nlzMe6ZYIzf3hoGZvXEe9KYuY3ihYSMm_bbiWYp6YyGRZyD712tSoi_TUEJR9nXVzvcl6glWDqy3AIBpkOfk85S9bKBPnAjwZNsi71KHjQq-P-bgAbn_yyUn-A5RliLdfavAs8Y3mxhn8VSfwk0h-Zc-HSk8UtJuw8zEmR07goNhvUXIJJ0VBlNEvSzRUsSDsmjpnmHR2qtY5lEC34sP7UO7DYGNJkb4m5dWCle-kKqX76nzbVIcFNdEA0DQO08zuMCdB4mjRFJbeg6o9ViLmCskChqNlYOolX-t0_bfRFW3eQtK4jKF5C822Z3bIADwAmPslT-YHsqPJR0eAdrhGzNOV2U7CzwkqTsHq8oSTJWhlOw3m2bX8uxXtLEBnePyUgeEgCa6S_VcjI7BnC6Co-jcKBDcBnfCXwvLN2Kb8xmy0usVSD4XAvSIx6Nqi43r-xn6JR8OnUv8pr4BmQq2AKyUqv0Z9AKmF5u2YIZOnt1vdCIVCgQdYTFOwchdObX1bNB3hHTxHcjenaXvMNrQ1vLxhB-YvUja6ZoLvfwU3Q-sFYmHnEn66vTAQK_8gv9-jGy-FaFZyJ-vlkRbavbqZbqo3bre3h9cFe66JrD48vZ-vui88-xID-s1J21If5eK6Q439emF7Gk5lbrDm6At7I4Si3Fh57HVtBJBO30z7-gwDV5kcidBYyh5FqLFsTPL64eSWWkwEM_HVog5r07OgAyomyUD_KqSpbRs7UPjzsesxcH4r4lZRD8CZmQqif5H3diJKJbGQld5myuLX0GVC5xeZ5Az8v9_mylU8QChwLHu-pl4&sig=Cg0ArKJSzA75LVJJtF4T&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUdVnvQ4YiYsNB3rofGt2pCLmNTzdGTw1b49oCBzsti3Exi2qUdolDTWzauNE9_818Kbvf3AdzEa137u9QFNSHueQM_KsmQTFGoWKd12zpKHKG6kKgQQ8eLrAgISozbOKTEoegfpSIpCwfK5dMMlTWzrQqwKD9KbfS0E19mtIicCBSNkUsugAgxpWssVnoTC7DXkls_X08AdxutAHeG-sv29ngZ2hIKU9FBYK4SAfi_oF3Dj5UH-8Y0umP37Ftc-wJGhosWOdiodtD1yhSL0S6_q5_aAR0CnKi40YYgtnLcbypD4nf7vvzRtowxtLWcnoMAdK_FT9chBoNi3DDn6ahtuus2TPZrxFf1JVrJIAlBobb9gMMjlZXhh6_TPyn454Q8G_tB2H_jRhHq6M2PrBNDhQUdP_lV-4pOwEf-96UFDtoA6afqCbTd0jTNdBL5kKd7onsaDiUjQzCvJGc2DH38dC7VRPKvIourOF4pZziQCjZzFnQHJvd2SgR9OfNYfJqLea7HQfhhLkXn6ZeCt0doVKkRTT0wlHJXSmvur3pwvC5FX-pJ71MTQ2MKm1_2Gx25McqxfDbrEz-f1-bIke3L1nRu6WjXOIUMqoMByy2jAMuEH41KOviUiQfuhV8LLL90EKpNFnV99NO3ISfe18NxnEItcwXid-zkCJBLH6fOWxiHlVrtZGRisDutPyihm1JgPVC_fRfz1cZKKT-6bTY3agwsv7n9GyOgWJQDunsJAzWPw18StegHyxR7Rs7TMQDll0PMVLUZCv6ys7cI_dPBlaniYzPkSP9FUbFjGSIMlZFDLdD09dTA56yu-kykC6ptaMD_WhkorOnrgNLOXNGcBd0zHbyncR6EmECWWajwXf-kZhOTyFmKpNE0CeGZ8OlKoJcE0NxS9ypsNf0NxQpC8UmAQzSn5IHERzQJd6TLuLXCC25joLzIl0Y8UBx9Lz1prdy4EbnXrheuuKGCjUUaT9m1wJD7A0EQ19S3-SYz0k2-Hlk2Yh7MOSupPrVViIo1gQx1UaF891sw71LCCa-_oLqNS2z32KMvUB3Yx6Qbg58ceSR7366L1d7pAGZ5kAWN_dFkcdzBeo47zSxkxDZvwGCaoGmtHbDO9quICIJFXJTrfenM_1lCwSVGSQP7QaGidUG-enI4hIf87ZZG9wFmJ8x3Vb_18m5_7sNFBTXMZYBp6b8FUDUoc8cSbtmJ3jtsyzxLmyk4fTzvzhX0OV8dmd9LK1XQsaOBpSNFtmCbr8KERMqqD3Ffl3VtrMiLbn8zAHSt8INFTfA9LEAXkLW-LTfgZhl1OmigLzKC04-j24RvLrLwhexs__SDhuyUVeuAzdBi4mUpC6SIYlxoGWxHKn7sNrDHc1LIJ04eG5Qqv4cBDb7YnRX0NxFnfXjUw5N4mrMJXiYg2JWWX_qn90EoMwQTIKOIW43jhXeSiILoyqbTmLtQb_gh_yttiIFchz8xTUa2p_nt6HftlvcvKVjB4xsFXQe5RJxk3Y0W7XM3BJAai6UbZABJOtFA7uADu9DeyM957xUpiPt4wUYr4_HBBQ23PmKr2aKrrsvuONCkebuQN8Chv4AiitiiYYhjp5r1juj8lrteT0jOpJsAUztaMzlZSGkX5mDXeJzcdSo5InzPJa5abZE_Y6Qgl_yCDtSg-H81LLmoWsLv6Q_4wBQGCwnjQVkONxJVcWcC3aE8EzBa7Cc_sOlSPXnd1soXR7sSm4nc1QELpqaPXl9EJOFPSThhmgXaFp_90iz7DKU5ksn5c5jxB6KDT8M86q3NhNLhbTxfnc84JaSqrJvikLl1JnKmXZ8Zvbx1Pgg5WZ0_0U-WqMVM_r3yztVnVJiNq3bbMZe5ZHLtYJULXsHUH9b-8L15JZb4DSzWFqTfp5AdRJ8IO6pRMdrZDUI4p43TPYOSbwEHRs2H9dcHUJLXAOMq8nxQdBsU8rkMN6f49seq7BIim2BOP7TFqyrqM4GtQfMMR8p0KfIg7xvIy5ZiE8hLiSJdHqpNNTW3TT4kPi1ftexCLWlDPxOSBNrPlozUSipDRPfu4QZoGlL0OPXIMbGMbvZ3nm7m9hwepDBCoVpc9PR9O-JoAEzTHLclGbowdI8DdZkXOWA0k_K5xBCMAD7Yi6EpBKi1daDe7ke0IP0Rx6LuiCY-W5b--PhOD_Z5tbYeMsOIltKlDiUgKt_RwRtA3ib0xqzPcbWUQWe8P7bEnYTsYptaMT2m3OccViQcj5Uz1pTRPrXaRR4wjJa_Hamcsy2IxYUBsTgeIBqCb7cS6MygdKM507dhCyzepZWXg4w91Fbnq1mFqFhkYKuE-KOUiCfdO_E-5ZHiEO0ASj_emED2gNbYjLh_ggJ2FqPqO4Z4kM_QUcG1kt3M4ZO_XnwmhLdf8UZH1vZNrDihmiAN)

DTBCON estimates the reciprocal of the condition number of a triangular band matrix A, in either the 1-norm or the infinity-norm. The norm of A is computed and an estimate is obtained for norm( **inv** (A)), then the reciprocal of the condition number is computed as  
RCOND = 1 / ( **norm** (A) * norm( **inv** (A)) ).

## Arguments

NORM (input) CHARACTER*1

: Specifies whether the 1-norm condition number or the infinity-norm condition number is required:  
  = '1' or 'O': 1-norm;  
  = 'I': Infinity-norm.

UPLO (input) CHARACTER*1
: = 'U': A is upper triangular;  
  = 'L': A is lower triangular.

DIAG (input) CHARACTER*1
: = 'N': A is non-unit triangular;  
  = 'U': A is unit triangular.

N (input) INTEGER
: The order of the matrix A. N >= 0.

KD (input) INTEGER
: The number of superdiagonals or subdiagonals of the triangular band matrix A. KD >= 0.

AB (input) DOUBLE PRECISION array, dimension (LDAB,N)
: The upper or lower triangular band matrix A, stored in the first kd+1 rows of the array. The j-th column of A is stored in the j-th column of the array AB as follows: if UPLO = 'U', AB(kd+1+i-j,j) = A(i,j) for max(1,j-kd)<=i<=j; if UPLO = 'L', AB(1+i-j,j) = A(i,j) for j<=i<=min(n,j+kd). If DIAG = 'U', the diagonal elements of A are not referenced and are assumed to be 1.

LDAB (input) INTEGER
: The leading dimension of the array AB. LDAB >= KD+1.

RCOND (output) DOUBLE PRECISION
: The reciprocal of the condition number of the matrix A, computed as RCOND = 1/( **norm** (A) * norm( **inv** (A))).

WORK (workspace) DOUBLE PRECISION array, dimension (3*N)
IWORK (workspace) INTEGER array, dimension (N)
INFO (output) INTEGER
: = 0: successful exit  
  < 0: if INFO = -i, the i-th argument had an illegal value