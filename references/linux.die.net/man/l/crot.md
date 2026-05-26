---
title: crot(l) - Linux man page
source: "https://linux.die.net/man/l/crot"
---

# crot(l) - Linux man page

## Name

CROT - applies a plane rotation, where the cos (C) is real and the sin (S) is complex, and the vectors CX and CY are complex

## Synopsis

SUBROUTINE CROT(

N, CX, INCX, CY, INCY, C, S )

INTEGER

INCX, INCY, N

REAL

C

COMPLEX

S

COMPLEX

CX( * ), CY( * )

## Purpose

CROT applies a plane rotation, where the cos (C) is real and the sin (S) is complex, and the vectors CX and CY are complex.

## Arguments

N (input) INTEGER

: The number of elements in the vectors CX and CY.

CX (input/output) COMPLEX array, dimension (N)
: On input, the vector X. On output, CX is overwritten with C*X + S*Y.

INCX (input) INTEGER
: The increment between successive values of CY. INCX <> 0.

CY (input/output) COMPLEX array, dimension (N)
: On input, the vector Y. On output, CY is overwritten with - **CONJG** (S)*X + C*Y.

INCY (input) INTEGER
: The increment between successive values of CY. INCX <> 0.

C (input) REAL
: S (input) COMPLEX C and S define a rotation [ C S ] [ - **conjg** (S) C ] where C*C + S* **CONJG** (S) = 1.0.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskU2WElmfQF_2zL9NjpTGi9lyGTmAuihcx4-ZA5kLh8Mm-1B3dDvim5ouSKk1-E7qx62dG2coFcH6z9iI1f93MkTzH4uw1xbYJ1CwuCv6ZGzL1eiWJ54LHTmbgr6S3157SWCEtx9_61m1I8vr9Fm61ujDSPyWjSM05s-4uso999ezacbn-zupjZfUGjAdYyTXg1t4gRH0Xltxl1HeeqPSKeX3qHslJreTY3ZZa1BpXLiYTOGC9QzzbhTP4lBbhC1KDzXBkkhoesEcT72NoL8cOZ0YnYoxBPjRuYwrkjd2BBzeQVuS4UgpND5_6Zc1jHgI-DpHzZgImyb6WXArcAjqsmoabnJaqmiCD_yWwlFiAZPrUe_VfoGxq5Eh6NDEQUIzb38DYWInttwPDFb2iOc04Cwk3kS_Ne-gEI7XXWRjN6hbXphgPL7X4m4ViWYK3MobXW7PRnQEn0yN0HvteBFXZfsOqAO6m7r4s7pphLn6GbeOi30_KhK4E5HMVDcWcAbYUkf26CQh9hEUw5ZY-dvtjK_n9LJgW1b0uz6myr_cbLIMLVSsEQqyAHng94O_SLnlExUHy90JgrreADlN-T5m5jdc22X4snM5wr8h2tZG5I6847OwTR8CBe_yVdboiEfkBaQSAre921cvaraNPnpDlPsUAlzxEYkuhWb5xgpfUphkw3l7NY9AS3vAR7YW7AQv1SXQ0siRyrYibIzcjwJvutZSFJaojUtLdxI11D363AUN-w2_H6UFSWvdbnc74Oc6xwJHApbL69dGCSZAMtpPQg55cNKpGRkIL8NiOMPI5DHz9QZBD1oIIA_7ENxDVFMvnGKuECuSvcItf0BNokQ5TW8cwowfyOSBJ9M3CVZGfpK5iFLttOOiieQ3S_1UkSc0fiSS3weOHwdtJC9P6TQyQsaYh857Vh5AUjGdV0zx8xYGvBiCcdf5rRCsyc60G9DdmSx7k1qURrOWOsXNLUsC-km9JqIQGNmGPNxaVTsy9f0ZKcXktSSB-cVf4nuzjaEloeXJbS-oE4-5cOf-tiClUqneVi1_KKah7QZsd2dtHdOu-A9rDASTHCzXZLrbvF3kWu0cdIa0cl-RZuzZ6ua5-2A52_xNz6nnx-tJXCYhEerUnlOIYW8BJCER5QZKi8jgHesQKrR0nPFMEcR9jRDF98XpOIhmWRtRtPDQuNA-YXdT-GEzBDrck5T0YF0WHAu-FNCjDCI6fD_iaSISpo1O-ckqZ1BbSWWuYGh6on7YjA0H-fbrlCZefNxrvSWAM4txxPWEyuUxVpxftQBPd0u0JMRjgHXXvkDA8xfO6VNkyGw9EMWWOEgJMjTtREc03jl4kUYGL5J23CdwbNStL15hZETtZ57rHO_AO_HflIpil-VFQ8BY1L_AWEl0L80LqYK3IZKlnw5k8Qgj1dgJkV0xMRfywGMnMzNzHcJS2unyV3W4PK2_CyyDDDoeWAywOVC93ZG5Zdn1qy13ZrgGX2fCr3yvx0QuwTp_REZYTbtw3X-f9EGFn_3Wib4l-o58JhYLKEg2NVc6MiP2PAOcOLC-_6BrAHgqsp_zoyynrQWVA9N663VWU23F92I5KsPWWTr1vPKcGWVaZ1uf-vqXBHRzUTFLqKvrNk_DfAdO44chh8sDIV31_zuS1Ai0zBxUBv7BObh6W6MP3oxmFJBhSr2R59c9ObjcZq3OdlK6XC4QgZSB96wIUpnz0ULiJniuPW9myEGCEajGevk3bP-6S3oGtFAIWBf-N9C2xDStKGKVSLVu5Qpc3w5-zRyPjNn7l0BWjCy_liVef0FyLjQ81t1gL_iWDe6U8Kpxk0PhjOorBVX1SJ_lPvXcEge1TMUdc7lhYFvbdavOLTYjf_qSOstCcvvq6wLPMeJIR-bpwHbjIf8tGoXjKpm9Z8WyTqKzKy0GoDfjPeaBjIvRLNev7zBS_Ii6D3t7PCQ9AjR1FNYjlGc8NjD_TSmsPrngooWTQW8Ed4JcNCzqTic8SkQ4hYDzGp8sf5DbF_j5GEU4ntnZd4E9FnRS7SbXAxdUX4oEWXDhVE3xzlu0vmzI8zq3kzIOsxtbthgr4ucQY3wF--Sf2pAvXLz36Was_PKEmHwdjibqUcYEpkCXZ8hRdZJGGK9TR34hTQj6H6MJKD5YZ1ZlaDXkDcHVaat-kK73tp-m0uNPqtFG1oW_BM5BMsK7d-TL1Z3AzgwCCDuRN3wFAS8pyMyYX0EwClvMKdlFIgI2MbnllhiGiTxZk5Fu0kjHkQEkIoTAZ5n1guO_A_GNSoRa9IG7ao924908DoUABzXeQnL_ch5NFQFOSIMFb3FpLXaP8BZOSGTc5AYp1l5lhxHy3jfQkps2Ph2v1S7EzJSZL01sSxjShDjvzt3juM36cKAHCarO-UDtb8EMywBwDhGi3YDdclPn5yFY5XYWq5pEtja9pBR2DX8I455oBCq7pR5NCADy9vBYr7E2DMDA2rZKoaJmzVsWwxrWavTSib17gzjPuo5gwrgo4T4ZwUUXcqUGiA_NazewhK9OEsWz5bd4p-9s9iNiVg&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSlqBZDBU__ba-83FE8B___BXAPbFStUPqwck7vOk9rsmrhjacYlroRYH3iM9hS-K6voMQX2q0vmBg1C7zVPYJAqWw19g)