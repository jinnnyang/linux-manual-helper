---
title: "clogf(3): natural logarithm of complex number - Linux man page"
source: "https://linux.die.net/man/3/clogf"
---

# clogf(3) - Linux man page

## Name

clog, clogf, clogl - natural logarithm of a complex number

## Synopsis

**#include <[complex.h](https://linux.die.net/include/complex.h)>**

**double complex clog(double complex** *z* **);**  
**float complex clogf(float complex** *z* **);**  
**long double complex clogl(long double complex** *z* **);**

Link with *-lm* .

## Description

The logarithm **clog** () is the inverse function of the exponential ***[cexp](https://linux.die.net/man/3/cexp)** (3)* . Thus, if *y = **clog** (z)* , then *z = **cexp** (y)* . The imaginary part of *y* is chosen in the interval [-pi,pi].

One has:

```
clog (z) = log( cabs (z)) + I *  carg (z)
```

Note that *z* close to zero will cause an overflow.

## Versions

These functions first appeared in glibc in version 2.1.

## Conforming to

C99.

## See Also

***[cabs](https://linux.die.net/man/3/cabs)** (3)* , ***[cexp](https://linux.die.net/man/3/cexp)** (3)* , ***[clog10](https://linux.die.net/man/3/clog10)** (3)* , ***[clog2](https://linux.die.net/man/3/clog2)** (3)* , ***[complex](https://linux.die.net/man/7/complex)** (7)* [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWKn7HDX0p7VCyVk8FPzdPiMZIY5cCDrCchJUMegHeYui11M4grHqA3_HoPCKQm4KFmbzPEXFacE5zpf14h3ES-_-5BT3apAlbWECWcqqktLBt_TotHP5Ig7Sx5B_YlgBxdrOhhHOgQAb_7UQcqcBDgzqEl4LRFpR5w8VurL7-SAf13_1uPtFKKFXqtp2rIBGuBnTPy3Kak6tY80gv1cjful-SU7r1PzwbefmH7R9hQO3L9YCxskY9V2s-AkRYDj6IjdQbmxhfxm_ejqKMPt5UCzbVqZmlARgBWOZBoUiNGX1LhAgvlULVxZ5t9pRwRqD9FJfJjhomiBsUJasogeWyqjcwlXp3DPB7bfQJz_2Hfi0u_x2LYCK9NSvv0KNCZ9sYg7YnU0LZW6vSbt1_gbbRKMGkN0ZoMN_x2NH7KdKYzV4Ixic3_79CZsoyjor9VUitJobSidaTdSyWDUf3ocPPKjE8BQGmIiT9U6pvPL7dqicVtZwVbo29UmSQ5-hB3I33nLhy5vEzLcc0dkb0jJMbYWxYtLj5O6Vlz0JP1FCTkyKRSZCgWiuXjfx0hK7YPj82nmLVbFA-6pCFKEbbtHGB4lyleRIpYsvcrjVGOIk-lZt8lqf9hTQQI3j5QuKqclE5NjkAalYsg94Qef8BZLj01H8I7BoCyrHGV4z_kyORn80ptWHJqKbLlVMs9jM6k45AeVggZ0VxtSdiazN1A2LifhjmHUP_vmb_caT0iARL6bnU34GpKql6iOp3l95Z-atHnbuZyaKKth7GPHsvmnUYKUe4nSe2UAZ7Ei1mch8Btwox9BKd6fREmXNXNqxSWyyHn1FZxYjYwHw4vg2odLPXMu_Lhvi5n-xUH6sntapsZSb3o9Hl17kn8F9YXbzLW6PdjftgEv4IM3jbDz9uWnDF6vpmHy46VYRQG0mjibCwDf9FlBNpD6CWwpq73qmrMZmZ9pEy09JsnkWR5wkjkNJKwNdzPQRHepEGEwkXUx4gKkV7XcTkj8F-BeWk1RYtMaWhvqTfnz67HNiv_n_E8OCXaMS7IkuOPNYSaZDG8vufGgE9W0Vh0LaBAgCYArThGdDfXGuFinmKhOIY2VuvDY4C_uRhJCZAgyR2fPXtRlY4pVxJ1kt1mn55oN-Vm14F-o3m-WF7dkpuz1fTmTlpwQnUSeCgrE6TrG0SBduSJRsxvhVBbkPUne6FUuiRsC0pPAmtLv9jkHmO8LYV_SnO8NFK1NuBP4oNp0q3S4TS49etDUmWjOJe_Jklz1ZEFSzI5XPW0RE-NtxRHFzed9XxWhxy3cDg2w86fbgVABShWRfkR9CBFe3fxA12snCzyxCgETw4cLDOnQWcefyev1z18IMFAwTG9a-abONsH7YWQB8UIffxm7SWUa2u07sSGz_G1JWeIYYtlysK781R_SAM9vhz4UAvWs6Rrd3Z50ciVkc0BQVQN2AC37L0REn1XSFFlnk0Jq0TYQO9QIxEez1IqFZW05nW8C_dwEU4hKbRUAPX2DolDP06HeuRwGcHwQHxIdVfg8UYq7YvkGjy3eDe7En53QfyUtovdeHzYdta0i1YBXwiQmnAyzNQi_7Nff66PnaG5Hqa0lVBepRrCF0Y0HCa8L4Y4_z43wQw81_ponxuAE2sDmuQJ3mC5ZBu7DHqF2kUwlfiedfRPBwvrMC1-K9tXNMinBC17uqqy6nPA-nlXZaksTGRgHpPqbpFUoAWXrP4SR8LFiI6Z18YR5r6G9pztF_1d91iVkED7FwKW_u4VCsAIXypBp8uyfiomNRAQyPAYvMXhcYzVrD_AIL_0jUI1BEh0Z02SaaGCYzV9w0DbR5y3JjjYGjH8tAYdvJwnwuYscF2alIV0NiI1WBa8skaNeWNQiK3Asrr2zgXSOsSG-9Z2IAy7TeN7572vucKWwfCUU5za0V-4fizydnra-aAIY0DsJ8rdhMplvdEaehmkAJP3eJrc7kJw-rlYO-GHqfMzD5hWHxGYH_gSOCBXN0Jb-IMRbBUlph3Uorwfdb2wx9390nnVPal3Um0DbXaK96QpFKorJ0QymApxt7aRk-Qz9vKACxK7XNxrWg90DD0QLLHquAY7xyKQp5ROo7mMnk4G550nbXixMSpzE97MFUzdSLyRcyZYVU1g68pr9k-oMsR3mDW374CBNy5JFFJpRyNpwXVYo9J5-r1I0fIYS4ZtO2n5pZ39z9Xpw6CCqk5e6DeJaNukrAqEkfIgazNTzGG0KsbmSqjGKxj3_4m0cqqsnYGfT5JqHUWf16ePadXIaFSgLXIdE1oEqVWwzzK-hHXh7NB6hDkoOy1XSRHt5mn7_8VexOd6SQf-Z8heT1NFOupejsfRqKoS2n-VZx_vC6YdnThmPHeCxlLCdDK1u_6757IIH14jxIq_qeURbnM3BY0p_k29LRFQg7QA_hvt3QsMaXQ8ZzJLN_LYBqP_hO8P7ldH6Z-T02vZOLJ1RmAT2-jIR9I4gsipjmoxwmAWFK3zIEo4ztn6aLYt-r3tr0rCr96cKEAjv4dIVavOIVVcElrmFrD24x_iZ0Kpj3EmkFZuNjaY14dpVg&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaR4ObFCeRocT0p-p7lyHR9swp0ZNwP-rjPUDSpXYv61r2LhCscNvZEaUeRhHO_MWUCEBANq5wCMzAgPLgXU3mD8gRHKBg)