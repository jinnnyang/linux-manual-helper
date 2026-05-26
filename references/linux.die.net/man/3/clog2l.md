---
title: "clog2l(3): base-2 logarithm of complex number - Linux man page"
source: "https://linux.die.net/man/3/clog2l"
---

# clog2l(3) - Linux man page

## Name

clog2, clog2f, clog2l - base-2 logarithm of a complex number

## Synopsis

**#include <[complex.h](https://linux.die.net/include/complex.h)>**

**double complex clog2(double complex** *z* **);**  
**float complex clog2f(float complex** *z* **);**  
**long double complex clog2l(long double complex** *z* **);**

## Description

The call ***clog2** (z)* is equivalent to ***clog** (z)/* **log** (2).

The other functions perform the same task for *float* and *long double* .

Note that *z* close to zero will cause an overflow.

## Conforming to

These function names are reserved for future use in C99.

## Availability

Not yet in glibc, as at version 2.8.

## See Also

***[cabs](https://linux.die.net/man/3/cabs)** (3)* , ***[cexp](https://linux.die.net/man/3/cexp)** (3)* , ***[clog](https://linux.die.net/man/3/clog)** (3)* , ***[clog10](https://linux.die.net/man/3/clog10)** (3)* , ***[complex](https://linux.die.net/man/7/complex)** (7)* [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXwFbysSyOngrvT4chyWesXxrvdb7L258rNqHbhEDFwGCMCe_VRY9nvGfmuAgFMjZrIt1L9YIwK-t0IjOhtwHvBpavIoGKQnBYVQLkw8FpAVqZt8SXMrZt0ZaxZ45shBDnzbVQDWsKCo-jFJQBLpiZwmgyH_uA7lbcAoxzIU-P7zM59oXZnuB9e7iQ-rTb6M6DmoMz2tsRslg3FAavp8vOrk2piapZfvOaCxE9uXijElLCmBLWYbPC5QqCnRJY9W6HDgITO1h68AKDDJCLojqEJpmEJQApgtf21cWPzjDGA1oWvLvfZBHVkmYBz2CviOVSGmfA9s4r1srtUSYHHmJ46PX81QOs3PpuZ6yM5YMi5dlwAOV8hnQ5JgsNxqd8iLAFHXMIBAmoKT2RbbvyGQ9UWxEUuECQ2eT--VzirIE2GxCnJ4QsMfhn7ymr6prr-DpdAGZ0SQHQv9CvHaUnAnpJxR4rhDZZjmuTV-QLh5FJT4HLDHBvF_jf-guWuyEWlk5kn9l4sbadU7Fw1wEQABntfMJPaGYEkiqadHuPkv9nMGEjzLPrfOvJOpeTK5i-GR3r1MH6wObT_bsnVyjhc_xlew12uZzhs1BcqTFJ8zzDTXWk2lhDK7OHm-Jw4-IwrvbFye6Zji0FAY9v0sD0MTItbaH1RVpnLwa_x7GQKpomHAOr8FitX5_CeC1oiN7yGyjn4WRx_2lrY5lD4ClGxGIWOPmrlXc4ZH-Lpd8xPLPLt7WGq4bHpNPG87OwXAkNQyznCQGPFIckNnE07Ep9B6eOsQB-YokHQxlGAtiTUA7x1TkosNNx4b4a_pH7tJHTLxq-cc_ShO9Q0-J8p_j9-NaviRGGOS-ktwXCqpMmFQgI3036Pk1b6dIRsDkNJrmDJcXdtg9WqkOhdY__w8vBLsHKoOGMQfcB2P70LBDwagI6DJQl_32b4gUTnrh726i-lCZFJ_aMVJjBDdEjkQWmmT-UOUeWSAHF3KsiAShZ7YSQx_3_UTaBXxz8dZHqr-xli50STHMiDhH_eycrQ41KzqGr7vhmNfWyNSzTr_WcTbNFbL_R5cLFu4bvU6E4iCSeLaQY_59E4ezdNLbIAAOB4Yym-4KSWWdu8hg-3rGbo_UK2iUTA2aUG_x4doOvtmYDZ6xqzoB00oVr6TxO7jq4JZu487SfVs8NK6ebEOkdp-tag3sS43Oqgg9PeljfUJiOMW-IcsKH8ugkG2h0-dIVx5d80cOgCV7snfDQUWJbIBOZ_bakCYOSrX9qMky_VSsrYSeCr9B5u4Xkyi8sXl4gdf4b8fBrsQj7ZR2ABRZdgJWtNlKBUdMO5lxTJM8Po11yPHi0uW0_pbuZ91w1Xq9latuiL3r95Lpd5d_I49qy0BLqrWEH40AAvAyHa4tQYOvbi6r7eMX1bjHyOI41LVpKpVH7eGRyyyem4jmpjpFr_VyvMDiCVteuHrsOWvNvTFm2OT1ASl9j5K2KdQrw7b1LCc__CjbLVl7hwn3QZD-JR-Z1vPhwYyJbOx5TEQJA7DB_3WVCo0z40OINe9MmZ3TJndmFic-1UVctA3AiY2cyj5K1c6QjSA_7et7ZXOuaDi1uRLT0psK3xPh_K_1atOVNTMQ0HF418aBhl7y1-rF6BpqOVZ2KVdjlKnySfMCwQrHyScsJdakWzJklncOQ4fcet6Y3bE-SZTU-PxpBcDeADU0jkdl3qmsyP4NpIvgeLP1E_ybn_z80rNBay_QP1NxtmDL8s1LaMiySJXVKSJNERp5ru1EcsuM2MCjTu7UbGcubHuiT6a32Qz0nHuyFIzc-kS3SbKrGpe1wvV99nMITkKctOY6rfEHv7sT1ExqN1cACbMsxShMTfWFjRQRP0ybk0N82Y3JMT9NXowHpxgJ9hVk52TJysqvuQ83HM9j5f4qMXcEgUodq62FsB4vwltu9oZ-G9b_zST55SaxpRKK8-pWoxzdWNIWK-QgWEbRAhS8vJWfLpYqdvo5VkRAlR3SsNm2Uwwp1UFn8AZienxSK--85Zx4pjt70BgOPlc7NNH4qwYfKwQRwUbcWlYpQl5sE8plMHKI5pw3Xxoe2lI4O9lRGoGfb4Yw-i0CEjUIk9hVd8rJ6G89RKVfTaEiaDcfYGDWMr-4vdyt02IaH8XDPAtoIrHQhZxSRYFAa7OJNUBN_gygkJVGA-hPXY28dkQkOvk5LKkyMX61ph3nZY2eWAj4KZFUdnmCd0ct9JD4hnSbsCPxn5PqTK10LdCYMbZ5hKI0MB7D3VlRa2BrU-Hhi-pN6amCPNtdttjjs0GQpSu7dRng2QUZenolIX7s8Xd-KN5PLnBTo4tgtMrfiE9xWxysmT47C5n6gJOEXFuotiO-FdJRmUg-z4x9gEnpZdp6r56k55-zOzagF_hr27Un7XnrpacJKp_XS3xoSTBAP9fE1mg2yP-kriIUIFjd0jJynpw8IVF3wP9Mxs0g1njqjT5-hSFpk2Nqu4WXBmAUGkeSEjDaVzzPYfX5bE6uZC&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaS2r5KcBe-KPvbZMFQ0DYsNJiP3am0Uo33ia9VQ0cci0TXQp0xgyXKTm1fXYgSoKrpoVmfCh89r2wUXdGZkygq9aYMWsw)