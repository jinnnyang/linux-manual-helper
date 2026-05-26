---
title: "clog2(3): base-2 logarithm of complex number - Linux man page"
source: "https://linux.die.net/man/3/clog2"
---

# clog2(3) - Linux man page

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

***[cabs](https://linux.die.net/man/3/cabs)** (3)* , ***[cexp](https://linux.die.net/man/3/cexp)** (3)* , ***[clog](https://linux.die.net/man/3/clog)** (3)* , ***[clog10](https://linux.die.net/man/3/clog10)** (3)* , ***[complex](https://linux.die.net/man/7/complex)** (7)*

## Referenced By

**[log2](https://linux.die.net/man/3/log2)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWbvgRdKBlC93_zr4v4aWQxrThqHf_DH1WcGrg76aZqfTTlmqZmc4Yxpl5LAkO7n_PY_DntcacufRaNEEYyqh5YRzTsUm6oKJe9_8OI5yOkoyxF9S7lixBPd-tbBQCZ4FeieTjGcXOMmDwC3hyD-DffReE0uHPWfdLTB0h57OPEkaLGEdVxox93I4uU6Ec7XNfSB0QSy7orM3A5Ixex6rhip9wNU9nwghWQ7xtd1pv_Q9598uEcvUJcNZTUynbvQBZGBiRcWLav_D7W3MhgqkNwbdsYl0hvlVffi0e14mzrbssYTG2njlc2aRdO3sw_NYmi3dP9zoB8yy0nrN2JC0F7LjomuDFYkCynyVuTV2zlHHHeyVtlbK7vU8vD0vLAL8MVGtohQdi2BzmM6T4G9W5v37KXa8URj4OHB4hctDHZy-2WY9l_0Dw12oVV1ecR7bE6hJPXr2YmyD2pEi-sTJ9pPjKqsQOqnvqgcqVD0Kw-s-oq5fqilrmRi6Z_O0_Zovgkky4khIWaXb7e9rMjJf1JhFPAMIRmomxw4D5qckFDVGVMFtkQtJ4nwOX6R1cphVL5b4pE5KweKrhmyjQ0_g77khVY8pr6mq3mSeEzhWqh4_6s2LxKRd0N5H2y1DCUjpKZsvzdLkzrqwUuo7SnZLXBrhqb1WPiI6O9YuVuqJ4ZwKpmnCXgQmw8Ks-1yEWKx5WddeE6a4UFUUOxnIpQmciTP5YSfAHmx3dCMyGnXFLwEcRpG6heQa1nql_6UH0f18By1qIa08bCfd3qpeEDfJVyg6khaCeFUfXZ0VS1exGryVD6cpQDvxSsuBeNNZ7U76VFJM7PiDij4KsX1sgw8U8fuzzUhbobm3o3oVJL81wo19c2KdP2PaTpxCPA-p1Ojvc7Ig1FlCvKHbkPVC0LMGqrzYlYORyUpVQDAEqMl7zfi43Ox4a4UUWbcqdCzjJQkkRWTDqdbP0oFPX-qU0awyKdEfSAEPRSYlb3tZslXoA82AyBbIxRI2fFTSP7OlDefZ_nI9uLIDhTkFls-dLunmqneGJ2GZ_4HlsmYETaLVwKh3KniASu0jTpaUOPkbzTCqdDUKsOWTbo2Edfwhdx6SSZwyR1F1JZtzfbcGGV_lr_6Qwhbp4mMNLlwfmlMq4ZtfERQDUbcvOn8yT0P9SSKZ1XFiwa9V19TDMFtEkznEYs6FrnAc5td4lhZEXAZ8XLsskxJJj5i8QpRmYevW8i34vsGm3Db77APXB3ZCIcuysR2Al63xwXN27uIGzj7XrPP4_EH3RyJAkU9oHNe5UKtTo3Jbh9RZc03kwfm6q6m3MIHIfS0lTtCSPcs8MvxJPBBavV5FeCAlZUqUaeZ4xQPwJQZCA-jBT-m8bPdQZOYHzLsLGoJ6giLmpEppwHsDTiG-I3npB3k44m_N1xvSapw2U__4lEuuBVt4DYmhKLf55HdXsprupa0iWT8AzODMxVPLMLciHwzigb0gzvUCjOMhWKOL1j6gyXiHqqAtMBURVfEZSm-yZqSgulveyTtlW-C45x226IRk-zjasqEtVdl0EEy3FbK8Tii4JsFlzI5guwFl_lO_IrTe1L2ISwz1jc92m6tAWvBW5a86m5o7Ds5Ubg8fB6vyviR58G5zORgVvMnfmkARDrxPmcEi4qs7GjA_5xIV4voy5eSlUNjDd6W-TgUyt9EO4n4Cd1kMtdDhBkh_q-Hbb-OmqAVhdpAKyp_GIRZIhIgw3JhNva5GhAEcK0d98HBjXyhztyMWIQ9wzXL5It0S_TDpsBfSx7ILQEfnkQEjQRRUYI2MAMMq4f9AMChUuqwjF18BA5KE6xEsl5AYgQq0ROVp4ucHkilHEModoKuw2OogxTBuM8SFNWQPnfuY8dAk8MhqWF_80lnbxFeWJeKw4w6_f6bXtVrpm0Rr-Cg7iwqa4aoN59VIN5k1rv51YBirrh_kjdDsdg5o1FnwqIDANkXfId7jfLPM5AhXYZyOZbOAhxycqSE5xT3tepqX9td7IZwi3HinQDv_MPcNwvft-oAlvHI4wX3HpMT32bIlF7zkAdqglKcrVKmKw7x7A76KHf6c3JXmFy4JfogBf6TDWewxYt7AfDh9XZNBcPEWbiZNOxBlM1DLxOyY39KywIJeIHjZfuS5WUZmWJgCcVlnabEmy_Ak5ldEFa1rVzYGZTgULtVzz5XZUcImtO_8drmUmELT3ep5B4yM7h2HHGfQT1qdg6ivW3FhvkJeuO93krMXjKePWIWlP2LBd2CcSPSw0x-6G6Ll_lLQ_273D2D1qMo_nhd9aLBK_MwHUi6t4GpWW-OnxiuiKY0v2i4CksucVnLwf5Ke5eFbrJGo9bLT9xVXRfSQAUYjhdwg4HR-PGWKxw90F2tL1vSPT9K0EXBdOc5HNK3qAj961Qr6QP6WVRCJIjPMs&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSOP89fY3baRk_vZ6mG9O8LNz61t_MCDKtHmla9LE7b1W0_B74mp73_aNtnRJX10Nlsu_2Rz2k3U95TFAOg5P8808lW-A)