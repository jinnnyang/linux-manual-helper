---
title: "syncfs(2): commit buffer cache to disk - Linux man page"
source: "https://linux.die.net/man/2/syncfs"
---

# syncfs(2) - Linux man page

## Name

sync, syncfs - commit buffer cache to disk

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-Ax1A4pDhIX6yGGlH7o3TbmDZy8buIILd1-gtXEAzOsS7k2WzH916bv2AT0RAVWjOjqsqoLHUT1OL9du4RMa0EWW7s2HJIaexcniLL6OhfZYXe7Kyw)[![Advertisement](https://s0.2mdn.net/simgad/1610342236209154600)](https://ad.doubleclick.net/pcs/click?xai=AKAOjstBjf4MSxbDmIouhAMe7LtPctWni4todMhgMd0oqQN_CMmnEL28OOFijwNGbFV8mptOLADM1HSFFdMn5LJ--UwEBkGV1fJ6OqrQ148WpdmFrP1AMo4wBOj7PG9PEWbdjdx9QtMaqReEtyEJAO5a6AE3jU18MnLZkCZNDRKeM1FtHQ1qIIQjKQsx1-eX0L1THTxI_mEt5_gN04JbGWIzpDTFfJOpxSejCtZyctJoSb_XligKvoYK06HzzyyE0zAuGh4KKzoiOX6ZeDxs2X6EIvHA5Z-CtCdS93Qvzb6iXQUqk88MIeB-HIWJvyr_R7rlxFnPHnU8CwwyLtuguQPe5LY0QBwCmDka_xWehgjjQwsrRJBheDgYYmPmOtdrQTPJPdW5dlvafExo7jj3H0QeJXgAuZ4szAE0MvTAXGjHULXa1yVntl9QhXhG3VQ6c2hapVL2T6z0QTyIPXyM39L8su_xbEn36dZVo0Xt5UAMKUp3mfN6qLpy8K-AYEfxlHh18c0nuwR4Nlmr3UD53ocRmFV8PWJaOiz-cBUnkvPMf4gmVMc3a3xKE3eTB4zHoljIZ6wfkCbl1CNeS770MRl3IMaIg4tZpMr0l7T7211vwF0jEAs93iIA45BQccBJe1DL8OLP6OFbDMKkXJmq03D3m9CyyEzrmMAxuF5bVCqCP-8HpDzVIY-BgQ2iHFo48yr0KwkeulZVIua3eFVfCQ9HqTU184U-GiOICT5zY0I234qgDrcZTwIcGmk-UCsOvtWkiludzjYH4VNaY_A-m68_svXQGrUP-ymtdxr5_7FCj1J_aK2A2feCr8t90_oB4DEJ3Dk_njkdDL9ZP68vpqoLIim8nT14wVbLu9CKLaEHjribOTyjXD8xepzqsKESe8m24UlEWXrglO2zy_aARPOHJKhSwQyND0Bfi0b-pxPlXZLAQixh-ZtmXGV_c3vsxBKjCj3-W85bL4SK8rAsXLUi8pyPH7R_pmyZGhxjxGV0ugGn7xOfFQLhu31ia_ziEVkBOBdXfj1Nhyf8jeh9yIevOl0Fe_pTAyvQ5kjU52VoZNontI_rrKv1frx_sl9WqU1uFZk0nR0pYMB3Des6AUZKKlqhKdDLQp90SY2f0l-HZdgz8tvn6YKMn-I--wb7RwS52-Mr5rEDJ_DvUSOSxZlz0PPJhLwggACrEo__m1BINt-X9wwFP8JAmWpbv71hJ9H71dWMvUek2qzSMlYQTezWtuZpr0Ftaq8CFeuHL9GeR7A8EShtqlcsv-pcc9WlvDZLfVmlEQxsbw_2jx_KdxQXh9VqcVXBDhiSr518Fq888w5494c6KBuM1eU5Vd2c1AeuVagmFNIEOmCGH2LjP8YpbXTtg47Mw06sexQrABccV9oYrL3PVdSUGjOFmD-htKtish2fZ6AZNl_6YxW2VmTcKMYbb1gV-EYU_0ICHMrixjAMalCfy-_eBXJ7Z6B06ktL7yoCm91FHmzdq10WCjT77PfUws3w7Lj5BhociJVjVN8yCv28GLdk9HzuTN78Rz_tjvRxHkLstoCpGrx18PUxI75kpwVPn7cNS31bqeUW8r5Csqz0-QmNhcudQPyFo4vMopBB5qHG1OueU3V0t5k0ZjuC&sai=AMfl-YTzJvB0gzI_hZu3Gy_nYzkb16wAgdc-XVXnplnkOewG3ZR29w_llJvXY739kngLSEAEhSiS-yIzE_5-tDrkM659tesL-HEteIUfk2WJvjF3wdXFXBjHbcjMyFLAPUgmjKcnLIHJL3x0w3JYAGFGPPNlkd7UUF4REpllP0AeeBDr2-FEpErDuYYxFEZYxOGD9iZQdsdvxBZtIz7CQnJ7A5IK3rHuecrq6MN6KtN0lA2ZOhrRitFW0Jc3KwCJXu5pj8GAU-3IKUUOaQukKTci7vFs3xbZ8JXHNXWJoaEemggp6o1ksIaEKbZYpQIZwvu1z92hfBac51iGIzFWy6F2zwgQqnNytjPzd9AkHWjlKJkeqfkWQXEgcxjKHv9RXVnm-ztBcPZVLWjacYJrqvJ3B1TJPTaHnFUyDSNMAFlwo3K00Nyz2JL3yru6h7IJYrRjbhdiKpCxHryNhIGm6DOcyJXSf3X6PlWol2MJFdngVb51czVrLE3pxmJCztD6PVs1XxacjfjMutYcNK9AeGwL6srjGPAwzOHFpY3WvwHQ14FdmLErBb0DAtRHeHII2a_8T6h9wGG2Xvr1iE4VKaLhQGNQarN8jqheQlwIPEqnsKzwab4fgSFemBSfWCFdDbBWOJKI6IHROADaYuriToLC06w6d2_U4-feTL7dyCef8Se8vLROHq0uFNzx0BK_OhL_&sig=Cg0ArKJSzODf_6NGG8FQ&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9zaXRuc2xlZXAuY29t&urlfix=1&adurl=https://www.sitnsleep.com/search%3Fq%3Dbeautyrest%2520black%26rows%3D1200%26start%3D0%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23822624595)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXYDtEngsF1mK4-RqXITPasY1IUWvShfJ8zdrFG9E3bPrdW16u7qmaWrdBVAJK1-MGjsceqKt9qOq4yjnt71pq7-C63rOPx4Mfh-1uyfoUNE4b5z1q59kHQ3AkRqxvMPJRynz9Qul6LuHJNMGAGeDJTIfCG-E2qkyyXUy03wFhJcHOMMu6rQKfSmUStLaTC0oycu_QKuz47vdSZc8tazSkzR-JtxsizHUtQWpZAzal24sKl-Y7dpohNj1R5wpIAevy4j6uNOqQigmikuJ19tnZosSzygika4EUKfLL7medVmSqlfNxjH--N-iXl9MZ2dHwDrA7t_oAqZZtNGi--KEaAZJyzTrwEWU5I5I0IEJg28J7bIanMJr7EHOw392dzM-tk11fhEL2UyQI5jeqLMs-jmmch8msiZtNpf6AmcQuxhL89fCV303wqdkyuzgC_HnLv6wN_MPp88B_J9x1FeIfNPe5pEBZAieiH5ET2MNHnQxTgLfxQrZoapKbv_G6d1YXvMFO_X4lcpi0pZc18OFtbxQhW-G4LyZb9ZS4Y25zvpWra2cLGgWmrzhB5S7VHTQSA6-9ebSxBcUATsNuI1ejZNRt13FQdGTCkHN2MZWj_lhQD4B_8ZF8xi6Lts5uhlXzkDs59UYhIUPaIK75YElDyZC6LFOIoPZQ8BfOVViRtEsd0fFr_TqiX-yHPUgfJNfM9D2SrfaCTtUimRIHb9UPUXMe5p3vKssy8gcl9i-0CZuLnOGrhuVBdKzBs2xtyCo0xeCFAuzsKqr58vZFvAULzindLAIaSHSU-bw1gJFUSGmh72dxtc3CRfUvndu7IJM6HuTCDXBiPaz6PNQR5x3DG58bLjfPKyhgq99J9d3XOz0MPurNfXae-7j9YUg4Ex7qXFaRjIK6r3KXo4EcThMqa_BliQFONqmrCKyBpuZzz_8UAY2aIhXtZ0fiyNVUWE2T9OPH24_Lc2H65KWWOVjx7nbqjOLo_nEgJjJq9MSJSGcAwkbkBZyo67NVz6NBbFIDtDK2MsPizkPmvMP0OZX5kJCNC_u_twdiPJi-9paHe8luPfWjFiWYdb6bSLick84oedwaXIvQkd6-PFPE_-JHUsoUTYKTUBGhzUwEcLuE7__BBI93XicSPaZg8V9wICXBkCVscqT8b4dczsAzP7exsq3-PeEUH3lEEhJpgldVin6lpNoQX3Rp17CsaLpfPwCV4CAPLZMMR6oIX6BcIgFHgUvgG1J0PvKk_Jc45f6IO1ADaIc8tyLJXIZOL1JP7oAKOlWv3tY9BS0gFhYU4kkFGYoKx_w-zPzheg5aBu8sZ9GX7ba8R4ZcprqF_sKEJdkWdc2YV3ttucFiMqJejfnVeBe-G7OugWsTzLccYsMkueteuhJypO-qfYKLSXG41aRjlygndlHIZBak8VZ4imAzBWcjCUhyNi7-yG7gViKcG21Hgp4Mgdzw-1cBeq6HzJSS0FWbY7APS5A1XrrqqX_ZdKyho5xgDbeeKcBsLJk0zYHfb7Votw21bVUmwoOCIL5RvD7p2UXwRAOS_hNCugFkIAZVv9kgyp9I-NhDkW9t_Bl9rltrFZ4ie0sMIyZj8UqBbjFIdC5mpGyk5UHo-KWmX_gGW1Vgoe_5ZkhA6Z1wTPeVAkvpXQC6e-lQusHmcKR3xOrU_852PLkx5gZpVpSQAl8kMiUqobGwsow5ofdLef5k8u8FjWlQuxnLJhba5afij3Oy-rQF5keeWELzxtW8T9cpIdF3NuYP70pLyJv4w4ZIm_LNi8g9B2HGcsE76c3PgMWaYnQpp4RVuxXBLf0wX8GLgLqy6-fWjTiEJ-r6blsQ-1NO4nR5HyeezGv1uZbD_XHCNQNVlVvenw3GYND0GSBO556bvrjBU0e7A-jb3KrWM3-gNDfdnLr4DqWPGio-ov7mrW6dw-jY94IEsC-4PhgLlUQ1qvFSkVeyt93EBWuayUjL9WpHYv-H4LzWxlFejSnqkgKMXxyWLbJY6kqJxqNm7qh1wFXydrV2kWxkH0weBH5nuAAibXXtI-VtFEXkMEr3RQ3heu4F1OYjY0bNZKtkJ_SyUWA9VVxgK-1egfgs8_J_rPxJmuz404urmCOWzqYjBLV5LJVxSmQl-i4awDw51qgOljsCJn1LbuiBzCxDTfpugJQG4awg3pZ21ZaPVcLf2jeXA_Lk14L2khMn_i9Uyavuj-iKvqwSALcO6_AjjfEwLJ0rsLCm5lQ)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ2Yzmmua4W5Q2rLsDPhgUnFzOpksKdSWJBNJWRJIqU1AwsO7WRPPRHHsl_XQ1AF43uFGqjTZlvjlwSbBljbGvIySDo6g)

**#include <[unistd.h](https://linux.die.net/include/unistd.h)>**

**void sync(void);**

**int syncfs(int** *fd* **);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**sync** ():
: _BSD_SOURCE || _XOPEN_SOURCE >= 500 || _XOPEN_SOURCE && _XOPEN_SOURCE_EXTENDED

**syncfs** ():
: _GNU_SOURCE

## Description

**sync** () causes all buffered modifications to file metadata and data to be written to the underlying file systems.

**syncfs** () is like **sync** (), but synchronizes just the file system containing file referred to by the open file descriptor *fd* .

## Return Value

**syncfs** () returns 0 on success; on error, it returns -1 and sets *errno* to indicate the error.

## Errors

**sync** () is always successful.

**syncfs** () can fail for at least the following reason:

**EBADF**

*fd* is not a valid file descriptor.

## Versions

**syncfs** () first appeared in Linux 2.6.39; library support was added to glibc in version 2.14.

## Conforming To

**sync** (): SVr4, 4.3BSD, POSIX.1-2001.

**syncfs** () is Linux-specific.

## Notes

Since glibc 2.2.2 the Linux prototype for **sync** () is as listed above, following the various standards. In libc4, libc5, and glibc up to 2.2.1 it was "int sync(void)", and **sync** () always returned 0.

## Bugs

According to the standard specification (e.g., POSIX.1-2001), **sync** () schedules the writes, but may return before the actual writing is done. However, since version 1.3.20 Linux does actually wait. (This still does not guarantee data integrity: modern disks have large caches.)

## See Also

**[bdflush](https://linux.die.net/man/2/bdflush)** (2), **[fdatasync](https://linux.die.net/man/2/fdatasync)** (2), **[fsync](https://linux.die.net/man/2/fsync)** (2), **[sync](https://linux.die.net/man/8/sync)** (8), **update** (8)