---
title: cpu_capabilities(3) - Linux man page
source: "https://linux.die.net/man/3/cpu_capabilities"
---

# cpu_capabilities(3) - Linux man page

## Name

cpu_capabilities - Contains the capability flags of the CPU. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**extern int cpu_capabilities;**

## Description

Contains CPU flags indicating what features are available on the current CPU. The flags can be any combination of these:

```
CPU_ID       - Indicates that the "cpuid" instruction is
               available. If this is set, then all Allegro CPU
               variables are 100% reliable, otherwise there
               may be some mistakes.
CPU_FPU      - An FPU is available.
CPU_IA64     - Running on Intel 64 bit CPU
CPU_AMD64    - Running on AMD 64 bit CPU
CPU_MMX      - Intel MMX  instruction set is available.
CPU_MMXPLUS  - Intel MMX+ instruction set is available.
CPU_SSE      - Intel SSE  instruction set is available.
CPU_SSE2     - Intel SSE2 instruction set is available.
CPU_SSE3     - Intel SSE3 instruction set is available.
CPU_3DNOW    - AMD 3DNow! instruction set is available.
CPU_ENH3DNOW - AMD Enhanced 3DNow! instruction set is
               available.
CPU_CMOV     - Pentium Pro "cmov" instruction is available.
```

You can check for multiple features by OR-ing the flags together. For example, to check if the CPU has an FPU and MMX instructions available, you'd do:

```
if ((cpu_capabilities & (CPU_FPU | CPU_MMX)) ==
    (CPU_FPU | CPU_MMX)) {
   printf("CPU has both an FPU and MMX instructions!\n");
}
```

You can read this variable after you have called check_cpu() (which is automatically called by allegro_init()).

## See Also

***[check_cpu](https://linux.die.net/man/3/check_cpu)** (3)* , ***[cpu_vendor](https://linux.die.net/man/3/cpu_vendor)** (3)* , ***[cpu_family](https://linux.die.net/man/3/cpu_family)** (3)* , ***[cpu_model](https://linux.die.net/man/3/cpu_model)** (3)* , ***cpu_capabilities** (3)* , ***[allegro_init](https://linux.die.net/man/3/allegro_init)** (3)*

## Referenced By

**[polygon3d](https://linux.die.net/man/3/polygon3d)** (3), **[scene_polygon3d](https://linux.die.net/man/3/scene_polygon3d)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUMdoq10dFN6dbXZvxjYzdwYiiTSJeFJe2iBmWfIw5GioMyUP_R75_5Y8wzWmwUZHPnzlyt_drgq2yauI-HvWSI0L8cv2TegrivMBe4GHIM-CuL_He3-8ODeFwb0rIm1K_TV3snVyfFKlVcsNrTix-x8yRsbPCAdxcNLhjqCn3mKlr94SeDFQQT-EENN6SdmAygGVumSscppVyjvIomL-QPqutWfZ9wSjNZ8OQF9uB2YA1A4rVuoL5oi2SfAAecmpljYUWd5I6rfrX5VnrK2kZ7eXjq9FIKBsnCXQsKMhEpqIUsksL9SziEA9ICEdRmPV5NadmOo4DrCtploE0NR2gqVUJszlseoAAx0quRtN8MUpHZ2byNm9NoSgvbur6f_fwPWTQxh6tKicHDXREs-H4RaCFqLySvvSfwWYLtbkLbMNaysL3T1biXtSOPJXJ0zifJ9sMvXg09uYYa_np3OwbTNvxr-CyNjSxIn7gilrcvDzTHAsXFv2m46_C_qrROp0YhHq3wrWFChq4eRfWtKx2Euv0CFIdsDae9mEVWKkmgK7370DGKlTxdlPQacwTOIfL-hE0CHs4YQWtZOLirbJye14NNGyhuvh6yhGXORXa--7e2vXlktZO3_IKhEdqDdxeE5qZTWDzHie084EVLZR_8LsF8LOqhzUkJ82N5onRx29iypuHylAgptmoMk_9sOA9ni1bLPUgb3ovpp1u1-ulZ3A69PTXi1keHsNpQNIzHg3-tzUkOEEWWbNCtXSfiQZZ5nXiI4YNrqtaSIEKSMC42fFnOL9KMaMqKyU7S1Z6ANJg9-Et3cGFqWljRbrBmDhkz0u1q5mOwKlOUiVJcL_4TqUIn6IW0jWSbqOvXy5gyoL25BGap9vJwE2c5Q54d_T68vpvzL0p09oAJOt98DRsIMQq0PCGze6aSaCmxI0PzHd9NSfKmwu4DlsglbVdQRp2OZ1PeSnuRv-zfVBccOrOFgjEztg82lihSdmPRaL_bXztlEknQfD-aZKPbkgV_hu6q9AvSjA2dQWpJxB7H8ivu-3OklJA7ofb9hhvBM4VfcymCSmGX7CXSiUp_HchZ9QfPfzvw2p181sxgE7akD1NL_sZV538V5-cr5UVRg-2DlM4WYxyNy322hk6r_bv6elihiWusyvwyBuQ4NcLRWXBjn9bwlYxVyTGar9Qryb236oCdozVPk1l2SP6MyvJhGWI9xMJONobq-JMofTcDFkOgQJnwJwGKLd0xqsxQ2iufS8zWg4IcMT2IzmE1vPwcu3w6HfnBJ1NZtP5kgKAOU2Im_1aUH81hPYwu5x8qKshx-UgvRy6Rju0JWUTWfPlQSVtUrXmRmrv3jRxDRPG_UwvQzRp-tcCKRM7zW6KVJsXsIPDucMflhQ_FZyrJmVbOcwWX0Q21P9B3TxRNY3XVli4ENzsL6-lA40CCybpu6sELEgfatpt-3mtvCb-mOYP5TLaRPY1xmLpY3R0uHRnLRwI_uJ8XKoHFYBU0sQGqFgkNiaKZpPceDoLOp53stcdxThCjYfo_4HB7_7RtTqe6QMDUAwwQ0LhaW3mdGUvfJEUNWQsE6Pg8heXXvhXVZv0SlDDJJbwkpGGICF-OxdYDlKZcMMPa-T21EfQBwmbESw0ObVxBbiWKYvajia6AbRNRNXddtQ6ngoEEp3g8WnOchLppqUfwdia0RixAm74h2PquVyQqIPSwCC5AmTe-hWx8I87YGYkF5aGf9V509HjSpbqSPiPoW-hslXfsmIvYTWtadg3DMCWXq1AWCpWveGah0FmcRrDjBOfULzVl7M49vm7iX1vGN1cn2jElm62I99pwQLMaNnQgTQjuHBF_mNHhkBJXg7Xk5Iehp4Lwx9RNMIYspVh9IKabQ6edzPWZP0S2Pq4dMzh9LkZodPqi89hCqRG_0xM-LosIOxFiAeXkoCLpr8X_PfMwPdoJqoHe2RC2Oca7fqFB6f0tbUIGDc4yOhDiIQi5-JBxZoiglHVPrS_wEmBEwJ_gh4ryzzU5FISN3M6snhzpumn0_yJnOT67kznZAvIS1D_3Z9Phk_un5gG_c2Kj2KFnOSUWgP89ZQGxQctiY50ENpAY6edcjNRYdC-wGTNPA4NpRFPbv5BOZZKF7dCFd5D0-It8sB_DAGgOJ-ioxJzJKHcpEID7QjYcqbS2T4R-RcchRZQgnF8i5OtF-dyfJqBCrC3ec1-S_MvcnEgp_F5vws4-qHEhjyF1nJDa5azjMMAJVnfhsBE61ELHEioBY7HnUAYNiSDvktFbFyrbsF967ljqPLGA1DOxPz7kZBkiwNFSGp--ztohuMUXd_LQJ9wc1FFNUKvaQdxe8VZdLlK6Xm-F2r7o2K9TDZJi9MVLgk0pSnyFBonQveyGJDvT0s3Nnij8jGfbMZAFbMdhv_4nHvtfzbLK_JV47Cd4eZq0lVI5SJciPk4S3QJuPSOPo_67huUzQPc2E6pLv4zyEljNsv6LltvV4N7P7fqwcTxgV3yL4UtOvg&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRsHKzblnaHHJmT17nXS82N7QCWx1SzYiAHiVGlnQhI7SVNQG66vsZoMOZFF00WrEBNC0nTyaWHiGgSuS9MNDh1weCaRg)