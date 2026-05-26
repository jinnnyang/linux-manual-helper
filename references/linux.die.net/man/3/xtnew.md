---
title: "xtnew(3): memory management functions - Linux man page"
source: "https://linux.die.net/man/3/xtnew"
---

# xtnew(3) - Linux man page

## Name

XtMalloc, XtCalloc, XtRealloc, XtFree, XtNew, XtNewString - memory management functions

## Syntax

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWI8k4TGU_ILcbnkMnYrxkoRFAHbicHVOB0XzNr6xB5SRBFLPzqDQi_eScYrSGAjmTcyOSqniUsmpJhGVWjuykvFwRWTjX3o1_VA3eWd3sIn_WFGn8GxJ1z8wWA9ho3sN-ahNS40EBRWQMqK0GyvUUHOin6O23nRZz12AifPTlrcpYZP8oCKy9i8VTHg0skpvWq9Tu4Zev7pD8_0if8OxgqO-T-Tj4qIb9UPbbseMXyb7IWn66Bo0NE5Q5aE_cecgRjYrWHYS2ksxt-oyKUNPCSrvzC0kqZJYj9W71NzmqschnJYRk8VqAkJdpqar4ucwxFh7E5pCscrO2nuEKF0fYnMd9VdLNH5O3W0xT_Hzng0YxXPhrsFsAwXGs4rBd8fvjSRNW4ixBI2GkRPukFW8UqknWSNW6UaNVLxfSiB3IksY3-5NJy1IZlVuATdtT5E9N_5yTX49xOg4Czye_HJZSZyJjqgyRcDDRytPD6p7dj8d-bsie8yXH3mlAyKkgxzBXIbG5_SHuga1OqeKBmMQ2u03lO37pgwdIz99v6pMW5k_Zmh2TVKC1yCo70aziOxpa-wMZKn4KuGHVchDrLVUB-8L8uTASvJkfDA8MHi7zUoTsW9qOGaCdBf7f_ov3N1saNkEuE-y0JYUHHixIyYPiAviUV6bYrwliFrFYvk2VygMc448lHK49A33h95AqTh4Vmlu7FI1_sobz2NuM5EuPrZ3TcMUTG4n7c7p6aW4qp7NrPWAeYD7I0tTjD_YlTHoQV2QU7g10BP53OSmb_EMv4YoHPDJL_mUa-paFON9DH66KQK5hhFFvPGM0-xL9DOveCSyU0iO06PFk9_bT21Jd0-8EuY2rkuS9QbQBnRXk448_W0DJIGJpuXZP_aCGqSriXdnkeOBxoKWlS0MMhoYYyvcYIxxs3wIYTvIenRgaZJrR5Iq-_JcfU9kbk3wFaEPAsDtw9RjUuAe8EnNrR_i59LnScg5i8O0z0HjhXt_6ek0A2TIYl4bCpisulaUYXpZu4isAF7kuhOUIvi8GRQ98kUXrBuFT1dghOO4rz3ieCnVhZEASGPWqzp5ywSQEZWO2fwVcYmITlYclN1CD4NG-cG2ooO00awfBhD_QoCXzqi0E5_uc9GHVgQZ0C621MRRkNV-oqmnKmE9DXwwickmldgjNjqIsjZwFPsCQ3fVMA7TKi6-BS2RaZFyGuMfGzWp4cJhHM78We9pTylNDpBHhHZfUcquzO8F6GUuIzJCpuzZoHlQxnSQAL614QtwkWiS68fBtWjIVDg3CD6pKidtFaTgoZyfKG3kUNtz85Ak-j09rvsTWsMGvODxC3iYpHYjpnrfL1MWY6AQ53Ulqb5lNgPwBwlixr68-0-uvG5fif5zp1ZZwxtL8aMjSYiRamZ5H_zE6E-edj_zKUHn_mWxiZhZygxCb679R6xAucZgRy9gzguSQEPA7ZrtFx6pU8OOkNRqhh3pG8f48hMBv8W_AlFWLNhAO6WWJBcWlMqEK3P_Fw1GbbaesMVHVVhPO0ZVQzETDhzSmB0_h-w426FFxGw430V5rdYAKxoda7lc4iG2MUXLRw61CPgERa4J0Tp5p8qMeE6i0XWVF0Zs3H1NMTbZEUaV4X45k74jGu8f6RlA_LlelcRCsuWGejmjJpp7poWw3BEltcu3PrxkjYeOs2rTYrtsUt46JHWQlofNHkqW9oyHwiFSxZjWp2K98V1-Mv6ZHOGTF4fM4Y7pF7OtzbiLnrQr0AyAp-YHhcZqrRhytxh1gu8P4z0WFB_uNTCazNVYGA12_PHZKr6_ryOeWinjkvKyhK6URTX9PgGLrqC16tIN-lW29Jnzg6KpqZcdbKB3xxh3-AMcDpJ1-lQMeGQ2Rp59wFOeslIBo2tOs2EbPek3VenGyOtYu1Ezs8Z1W7cJe0f0YWy0Vk20jlWOg8RLKfvQmiIMUlrbE9HfMQKesjpMDeBhhxkJg63oqnLQKKRSDjdNHC0tyNE5tmAxC5iFZQh1-YnFl15NT1X7lcs19G6KRHvfLqy9XFmd39HPu02QdbqabcK7nnVjeWcrA23qWEUEXcd_PArAxqfm97saMLXgiLOZ9bvIXPyTD5qq_WwROVK5Yc7GRsghE5m6e1xVMPSFzGSxcbKmB666VtijL8r3j0UvOoEsbp4jQ62TCXbu5JOWvKL9BGpnaNdy88qgJ6xL443-lebD9IXiT2iM2MZzpRLnAwXh8QUnQYDQrXb31e2Y1ieFd76Nqf_lQyQwjj_ZY7Mkaa8VkLZ_udOpRpuewYzKwujpkJCT2LQ4nUKJDF1IKkBYfeAAZHiPavO6U6ztGUtMaQmp-s3Djo2Klygh8HbeH-2obc6cgTRSsviowZymoHT52_0vqiBs7BqhfARVeoWGr_0aThWBZqMvnRo_7CsYscxti8DU4GTp9dNvTiZsUNz7fxc9rRXFP-VvKTrpb5-GLuE1-9IGJP4jxC-qCIx_06Nkq-VvyylhoqFCkE&opi=122715837)Learn moreReplayLearn more

char *XtMalloc(Cardinal *size* );

char *XtCalloc(Cardinal *num* , Cardinal *size* );
char *XtRealloc(char * *ptr* , Cardinal *num* );
void XtFree(char * *ptr* );
*type* *XtNew( *type* );
String XtNewString(String *string* );
Cardinal XtAsprintf(String * *new_string* , const char * *format* , ...);

## Arguments

*num*

Specifies the number of bytes or array elements.

*ptr*

Specifies a pointer to the old storage or to the block of storage that is to be freed.

*size*

Specifies the size of an array element (in bytes) or the number of bytes desired.

*string*

Specifies a previously declared string.

*type*

Specifies a previously declared data type.
*new_string*
: Specifies a pointer to write a newly allocated string to.

*format*

Specifies a formatting string as defined by **sprintf** (3c)

## Description

The *XtMalloc* functions returns a pointer to a block of storage of at least the specified size bytes. If there is insufficient memory to allocate the new block, *XtMalloc* calls *XtErrorMsg* .

The *XtCalloc* function allocates space for the specified number of array elements of the specified size and initializes the space to zero. If there is insufficient memory to allocate the new block, *XtCalloc* calls *XtErrorMsg* .

The *XtRealloc* function changes the size of a block of storage (possibly moving it). Then, it copies the old contents (or as much as will fit) into the new block and frees the old block. If there is insufficient memory to allocate the new block, *XtRealloc* calls *XtErrorMsg* . If ptr is NULL, *XtRealloc* allocates the new storage without copying the old contents; that is, it simply calls *XtMalloc* .

The *XtFree* function returns storage and allows it to be reused. If ptr is NULL, *XtFree* returns immediately.

*XtNew* returns a pointer to the allocated storage. If there is insufficient memory to allocate the new block, *XtNew* calls *XtErrorMsg* . *XtNew* is a convenience macro that calls *XtMalloc* with the following arguments specified:

```
((type *) XtMalloc((unsigned) sizeof(type))
```

*XtNewString* returns a pointer to the allocated storage. If there is insufficient memory to allocate the new block, *XtNewString* calls *XtErrorMsg* . *XtNewString* is a convenience macro that calls *XtMalloc* with the following arguments specified:

```
(strcpy(XtMalloc((unsigned) strlen(str) + 1), str))
```

The *XtAsprintf* function allocates space for a string large enough to hold the string specified by the **sprintf** (3c) format pattern when used with the remaining arguments, and fills it with the formatted results. The address of the allocated string is placed into the pointer passed as ret. The length of the string (not including the terminating null byte) is returned. If there is insufficient memory to allocate the new block, *XtAsprintf* calls *XtErrorMsg* .

## See Also

*X Toolkit Intrinsics - C Language Interface  
Xlib - C Language X Interface*

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWlpMeOAQqRZxSiT0i028O6VQ63jWIAWOAk2cIdzAlgRA6ReXIZHxIoDCbd5er7IWRmhGqUUhPyL6l09Qin6ZAR7g-nfbJQTIHy--uGZTzrjwGe5jup9EZ2rJ4GclNTccDXEOHOtY9QVGsUow5p226sZ2QMgOgMsY9MJXZNfPOOILKB2k7vj5hmEJ0eQ7QjqwPp8cuUlzVyJmSsu9TH83XuFvVtFf8OZDlXiqYXE4R1U7cQdf4P4eEAiBQczvY1EWROvi7rFxiSPwQ-5x0gkfCx7sSor9fMjhcfOGoCS9FwWxm6UhD9Ja9INESEZIBHJguojbXGQ7W91kQOO84Lvhoa0cOq6Px_Wt5dsP7lITtoNfsbLh3igDs5wqmFTEanRxg4eNSZCR-SK9SecZ2neyjLWTFLiPe60xCQ1ECk7fTOZEXVbaiGPSDhkxqbMiNPlmJXhm8OnqwT9QNabiNsFtFAwlRQo7C_tiNOYx4tfXIE1CuJP1dW9TUXdAFlQFh4Lil0_h3I8mH2HSnodyJ2KASOzUPv_FaWHfPPfApsMFP4BkZQ9bwMHW3E5cjdznJJODMWiGx1aJtMVMzbY24sC-p6Eb5Y5rnm4M0aB_2HLd2XWb5kdFq5ZTRZE4uoy_0CwPaN7H3qJmXkIgqDPGMRos3TvCo_iqnhTgdj7QeOesTg4_ikSjLOSX_-ESGSrVaDi58IPsiPSQRacY5pvqdAC0NlqhozxZ0RVsMWr-FhobR5EcR5xemZg1SKP_W5PjntYSfkrkiD937x-Z-ysYZqfn7IB1EC_Rb0Nqi6L1vfEwX6WiAjBCa-rocmhCY8dt7ZFOtFxSRgtP0hB7iu0bDhCop31OGJXL5t5jwIHrT8dWsPPnp-Wzb2XF6LgD9iO2vrNxpXU_KY12qMcP9NgYdXEU16bQNBPQdZJhvR--Msi_EbMa3zrcaUPPXcjdb4fPc5QuVetovFIdGLuRFkrkOxSee7wuPeNhH1Z7lE81RWyPNTePrN_HFKzu5pZ-uss4ixDd0UjosgJZNYwTVEq1lO1PHWWrHRVl8SZNOneBqwedc0doWq-bj1kc-Nll-_OSZnJJLv77FuNhC4wRDmqCaIjJvSCzXbfArEcHlWB6ToHXa79EoALIOcQWF-Rhs5Ra5P6CHYQdrGrzC7k7D8m8Yp8u8MslkSFvgtz6yVtZEDM-X7-hAKnO3Fnu5eJNuR4rQ9ggpFZo-PMXiHu-6gbKinA1vF9mUd9eXDCMmDHzQFQOCfoq7ogJkffeYyxnQwu_-26Y154zG8vJiXD699de77a87Q5T0HOS_uOGFSngK5b7QgL4hGNVI1Aht_Mm40Nl-KpuTaAxuvkA5IGri6PuiDSFZmU-YoDeCQhnNRhznOs1nKUmU5fIO8SPizcc9D3nipQtoNpt0st7lpRvgeCVeK4bhjE_S7lbrgzUO3z_UWRCCFReQ-jpPGHAVVxSb4_fcLO-G7DqVmsqW-vgcWNx_M4K-MpDVUQ04F4HOaaoRfogx0m1709_OCfLaIVhqngaj-DgQroL6I47cKk3k2H_t2Xj4g24vi7EXR-QUcF_G5f2SjpkIR9N8dv6ra5CWScZNHvsfusWJlEfQS0kLxAvHpkpEA4LRbT7tJiJd_gwYjtxSw447_LwcOvKt4YOAvxMTT0WJloaCUU5MkYPyKqkqjdCgbAQnieDHr4OrGx9uKmyTGZsa7xGJqa_0Bqs0L5dWfUawtZgsbStbe5gseev5R577PuMdXHHDDy8RrVU8NRWN4A9U9fnXVKmEjSEN75HTpNb-1_R0rCdM3mwEEpNKxdwNvlEsa68Z4sQj2HZAdNFnaOibzlSPZA2my4RQkOPH0wYbSTLWABlXXPMScaYCbXyOZ0HV7tLkhF11Yz4aa6atEVV-TlxGlgOeIyzlV5uqcG5lTMsXgfmyQeMS2FerPLCmrDFyiLsDSwbiTfeOuOALH2VxJ6Uw5BoTviQ7judU2pFmlcNdFnHxgnWGIOItjC5MH-wTS5hKcugo7owJtMRllTEi3dwxOrK39VAK5rbrYqcz3gQJkXR6HK1AV0uGVHe4mgJR2nG0dL7PRvDV5Tlj-X0aNfZGOHNRKwly-_FFepo5R4g84ILIQIHsSVibeT8aMFY0kJzQltNtc7byj_qj-t20hql7U0tPUKrsXDYPiCZiScGYX7g9gaG9xYLt8vGj-FaEQC0SHiEl_vumsmrikheNVKVfoBzd5H36UX16hnaMfHDL_B6rPOmfK9lhptz-UMUyeQOvbrTMC_OeJTtWRKJ4djPQOrh2uqNVZ9PzIUcxVN34bPT7EbgFFOuUHFvNxpcXUrFlX-xAFCxgxcssDQjOyi6f_PvD4fGsZYnY_Dj7HWi2prSCumCcQX49TGXI5TB4M7_taEBu2k30RonFVs34lWuhrrHhhePhU8LioQJq7xOZ_OaXksMP9-mGKhtApVYPivjRWV1J59nKGUSSrFgJo_z73kRBUuWxAdXVlE4eFYGza&opi=122715837)Learn moreReplayLearn more