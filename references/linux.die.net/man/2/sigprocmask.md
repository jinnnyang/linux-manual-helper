---
title: "sigprocmask(2): examine/change blocked signals - Linux man page"
source: "https://linux.die.net/man/2/sigprocmask"
---

# sigprocmask(2) - Linux man page

## Name

sigprocmask - examine and change blocked signals

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-AouohKuHAIccirnhkkWevqV3EiSiYlXZiqWGRsORRy5jYCesMHo0LGhzNXq62EXSkH9hO2M10FBVQQcA3oV_e1_mYJetXK8Gz7WLh8pj8EypbwhIA)[![Advertisement](https://s0.2mdn.net/simgad/1610342236209154600)](https://ad.doubleclick.net/pcs/click?xai=AKAOjssqLyW_TvOLU2Sw-Nj5aPo12Qkbi-LXroCNDg0fvC91hBqKKhZ8XIBcbURm8IarpE_8-SkBYSNu1S3qCn1KJHyldxFnvHNR30q3p2RLlfluqsT4vse5U9_Y1NU3ALvJz5HBbh0wRX7KTLZfxnHJQeKBJXXhOsx_hXY3RCGDITtiNJdzXM45JnkkguAaJZwh_z-sSDVEmIJlqx4-2WUwZx9TNp1Q7bE2vNa6so8SN2aTUTQXJM02EBZIvT6i_hS3K7QLwC_SpVdW_VyBK3OqHMf-PsBMd37crtCuX9imIUWQmew-zY6nyBmRiPsooe9QA_xnlANGiXwa5vopzfBLzFrtaRyNpW2lsLRJm6IgKc4WEYQJg1B_m9VPCmvzUQySdwUuGs1_lCa3H53lpSl3EOULMJeNhy10yArhzPuOu1vT-oVSQOhDwUyN9UFTeo6zRQkdPjTZ6RKuy8DizrqhPasULpTZQLXKVLc7KBCVebUyXU2-T8EG1ciHTVy5depAK8frEYVYeaOhaiSgD0z-q2afE7-npQmbxsoXYmkSHv7TD4SrkidIvgebMRouym7qD5aPjvQwLV-pVeZjRCy_xJtNR9rM_z6g1srGuxNcKL5HCOVJ63_-Ho0h-j62N8lijXh2J6kC9-JMHS-1kgJPMtFGO9AfvXAHEEGQNcZNFp4H9GK3m7TgooDjDel46Obe297wOYiz0MIcNCZLmpRRlZxRBd7XaCaNVVTxIdN__mW7n8ySPzL4WryVP9ZR6zLEnw14ZHO-DPI0mUAJF3YzmcSJKZ-j4NlY7mTLlzXjJEh7wPFVQtZyvjq00KoeUWejsgT9gFGptzFpgDLLbs875qDBZG3gZzkWiQO-I0Bvjf4JjOZLdfuOe-i6EeT-UDwiIMr0k843aGSnVlZJY1DBRszS6li6EvGYtvS-NJ3K4ltNCYyb9LQylbNzhjGIICRw5inJ2TX4vT3Jkz90YyVW_vbIHH0cAW35UHKCQ7XRsFMI7ORW3p75Gwv8KAha2JAEoEfVRLK5-pt4n_MPxUA-46JCbWByluEoC1Jsscyd4RbRKxOdqakDLfEfjPpDkD7fFe-WuiGYiWBFUjbxTcbPNGUb8DLAuQ_X8y0Q4Ll0ihjRXTwtHnOnFmS-LioYrAIvyQcanj-4Sn_7TAeIFgNUc8FqlKYX5pQUdh9jvf1BDeGXBqIBfdbKv3qIISesVaC-IQzsLNGHJ9y-qzbQSJavBl3wmKHTfgcjG4s-k1I6rYkqCSJ7ZIHj5_dVe4vuhATJeXHwI1RjvXzpUyDps20GqAKwQvCauA0rGVEhGUi1nethSDePN0JxYoR9m6hp62S2Rz3r1aMrlW6bsXamhLMwNNQR9hhPdj1buV8iRStqL3KvUTgL0zdDhcccraAyI_yQkMHseBqSqfPupnQptK3_Bqs4vDgrmALIksvVkAVbnc7eNMKWrrctrKjlZvYFEEgKAsui-TiZVFAn5mIxNO4zeiTUKLiUIggH_T2KyyG2Jt9eNPDyJyu4sT39ucI7SsQp56CP-HEnUfrmdYcZiNkGPhOfWSvpeWnHhqlWofciB6kc_uXm8LzHuwcnXdzmX0m1AxQDbhfAT4ZR9EzJmeAvZ3xLnvJgnELgeB8&sai=AMfl-YQ5N0Fw1UBYYKZuSni9bfV2Q2Aoc9ntKM3U9JiDPd5CC3Pp_vFAFcBSwwcARAJNinDx7A1L4lWP1CSrClcBHtWXgGUT7b749jJEkowHMEMOwqQp8ILd4PFrqKXJmAiF9zoepojXRGst7YTd6KsYR_oC9YgQw5cGlVS9J0gQlMphZGNXbK9AkjBIwkLa6-Luq0pTVuG36u9w0YknDRxFMlHkOZ4Gvdl2WsPqJg854OLTPdm1wdgQ4YYYmrZB_iHYXfyhW8CiT8YgkhpmeYiROXN-7bd25ieeHfHHiRVfS3u4j2idvgz8GULg-idxCJI5lDdwtT2gk1JskmGi7fx_8C7jJHtYh01I3SQBZRZ8xSHY7altS3AOVrcl9yB3a6Vwgf7Ox-7nBrG--i3OzaPcZsdjfzny-g6ojxKHRB54j-R3uahm6Cl_9W99-cgAv2JOd4D-OVcy8hlQqePVvUFM1D7uwFwYF3RgICccoy-SvGec5gy4etSp0dvBKtrNRQ_b2uIoexF5sqUDnMx6K0m7F6IgjX1BZOs73UiQO8b3A-DPMotmZmt2DZ2wM8Jaz1bYj50Iiyq0pNb-GuGRUAKGDw4NUDz_mHc_N2NCzljN5rviB9NI2tztXEHGisTrKx2dFLGVX2-rdukADkLSlTklZoKBMmyRdeA_GGAzMLeAdUSz8SYrrVD97ymLhwU6iwVF9A9w92VavOGr3t9TYIwIzNvdU_XnkRCTy0dIGn3IQdxYQfTV9PoayGK4wG5A&sig=Cg0ArKJSzP4-NNujHz8Q&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9zaXRuc2xlZXAuY29t&urlfix=1&adurl=https://www.sitnsleep.com/search%3Fq%3Dbeautyrest%2520black%26rows%3D1200%26start%3D0%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23822624595)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWh8Y8WHi6ZH1dJgo-CqpoIGAxg8jiZhtdnVnnAYhiY3tHGzxaIMBMQhOQo0C0KI6HLF_yEgsY8pnnU-rcZkFzRu7cf2QEVur-avJqae69jkASKdPDXTeVV6TVsoTZD-jdsZiHsLzbk-JqAnXsAfJbwaA9VU8jTvAe6_9ifdDe_RFN8cL6XrSJjzXxEt0P6c7tvbXDKi4DAv3H0d3YNnRMz5iWW5IAcrhzRjnHwt7AOgMG01DbD8lYOEQ7lUPLkWcKQF-Dj5U1morEG017Lctc22SrwzFpD7_p7v5ndmmiQOfjSdWF485brky_KwThxWcDJ5ZZfdep4ZKXr7BffwKukB6ZARci8Nd1_BnmS2wEJlYexAJSnuBwnLLMvGfxx80uXzfwndyvrh4mRqV_wEXiT2zr88vzUQYyky595Eyf5hhdigpuN9Uzaul9dT9CTZ4okjxaLJ-LHMwUPgmGjrul5t-LikLx7p1ucBHSoibgzaKDqLs4vB16aIi-VtosvR2ka2MoFNlXYJiOIy6LLyX-Q6cegfK-ctTW9L78TDWtLWY9IjCs7YTVLCnV6bnyJ0qC2wJvtZrT3XWI9-O5EsG5v6fAYuN97HKyqYd7FORVMAXDFIRL3RhvbwsfEEw9p7wcpRgmmOrcoidN7plqL57JI4Msoa9LbV3KBQBmM189lxcyNosL1435GkphaOwHCe8ZHHCVavE04R0CJ81BnGxDJCdn52mDcKoVLNyUpGoiX5QtD26hr_P0tLzV3bvOHW0Lg1kLF1w5KFU3Wjx1Htra9Gs-FzhR4JzwtOamRstoy_oW4mKNq1IlKzOh21hBJm9uA243lMHxiIhQ00tbO-7EhpdhhvySTs0X_OipuTRh0E9oNYlGWGVXtrOpZyj4mmIShIqIUB3JRP5UczupJznswclmzglb7QPbQlI1-b0HSsZsDKcp_h4qmoTCyzhqM-QWbdS2TlfpRQ-kEFrnjGdN5JdFGjaMHh3tn7SGQfov7tTLEQ5rSbELcaD8lo5Ni3F1jxExYcqitBqQ9kvstRFThXYYLgyVUhzB0Je9vl7cK7WfSlblxNSbWz5fMR7sMyF2aZC0INn1XqQs51QmCJIuogLYCLVo_xesYzTBPODBRZ-8Mr1tJ-yRBFrDTiEoJuwp_k12RF9c_v2-n9SHbCwNMykEZE-tLwUUvcLZs8rQghD6e4ypyleHei6Yxez8bkaGuhhcfXXOkIstUUFZ_1_KgUjSjSrX_nRe-CCysVSlFT3ZbP-iL9jsGoSSF3qr05uNJL7sAQKYVKbCgzKRqJ4V98PwUzI0L7vMUzH4Kmj-75ocPHWXlIL6qFIrBgQf3F-D9zExXc6VkcA_4enhxDA4ew8Vr5vypRmVG3SPD0yN7z39bEvGWzurj8Dq0fah_uNYCpwb95kexKE1wd3HLp3RD9YOqxSO0jEpKIAUc6voyl3WgBpYuigXUoqtwy8YX-6Od1iRrYvYissMRIvLg4FgEOmJb0rn4-mj6YIkl8krt5-OUAwJyDTGuOI-w4b6LVwC5n0g5vBGTavcpvvBgK_RoP9-s1wUQNMf_oWBliH0SK78nuc5LS72CVjTKgLhlV9Cpucg6MjYcflmNP3zAAGXcJ8uFrG8bLjbH1fwJ9xibbf15BUNUxU1GEHkwpYbeMAXCto9KpKYc37Vpvxk68ihRaNehj4yWVZshwLWt7geiC3eA-KxiKaBWkIQa7nDXbhAR6IZobNyrYApOUdGHziAKR4yM_ycCCRYEbA8eEo86buTMQnfr1v0Tn6vuazT78Gcu3_CsmksX6ZDqgKcNwbeacRyMMgzKMN4YSkOREVnR9G_RxH_txRnL1zMsQyshrm-8lyVKv8FuWwao4E_KVOy6ymUGHFAr2XyF3erGpLuqsnDiZJJmelJytP1wGoLupDj4MToRSvZFEs5zmpeotCsslczQz6geiluZYss8AbuvJDqgdTZkUZDuA_GPekzfYcKzwnAm2V2F2Q3Epo_iEQztxfxMBVAgWu0JBgTZ4UQr0kyDFMG77ecZYaVjYtUO8iSPipGTjDfpmHE7IP6iKST9kQJY8YGVoULdWfwssoL8h3qm--Tv6btgzptCyX4gzdwFoOnUwX85FxDpprFFD3X8qwt0DRpRPRLCFX9B_GCukYVhmdUZMxsALmhSBlDvGwvsVQpmolcDE6Rb8yoUXNGUeZTm55p7WCRox6CNHOQZRHDBQreMES2vKab_XoqiAcxS1-YzrWdTpBoTqRfb10Z5YoVS0Ra1FzlPtuh4mlk)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRgu3Ho4aBNaact73c0kGNX9RTzXdx9jAQM7IHsU2zO7KXoGBP0AOc8J5kJ_-cHUH27I95NGQ9Ey5fVRBn39vR5bt0RnQ)

**#include <[signal.h](https://linux.die.net/include/signal.h)>**

**int sigprocmask(int** *how* **, const sigset_t *** *set* **, sigset_t *** *oldset* **);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**sigprocmask** (): _POSIX_C_SOURCE >= 1 || _XOPEN_SOURCE || _POSIX_SOURCE

## Description

**sigprocmask** () is used to fetch and/or change the signal mask of the calling thread. The signal mask is the set of signals whose delivery is currently blocked for the caller (see also **[signal](https://linux.die.net/man/7/signal)** (7) for more details).

The behavior of the call is dependent on the value of *how* , as follows.

**SIG_BLOCK**
: The set of blocked signals is the union of the current set and the *set* argument.

**SIG_UNBLOCK**
: The signals in *set* are removed from the current set of blocked signals. It is permissible to attempt to unblock a signal which is not blocked.

**SIG_SETMASK**
: The set of blocked signals is set to the argument *set* .

If *oldset* is non-NULL, the previous value of the signal mask is stored in *oldset* .

If *set* is NULL, then the signal mask is unchanged (i.e., *how* is ignored), but the current value of the signal mask is nevertheless returned in *oldset* (if it is not NULL).

The use of **sigprocmask** () is unspecified in a multithreaded process; see **[pthread_sigmask](https://linux.die.net/man/3/pthread_sigmask)** (3).

## Return Value

**sigprocmask** () returns 0 on success and -1 on error.

## Errors

**EFAULT**

the *set* or *oldset* argument points outside the process's allocated address space.

**EINVAL**

The value specified in *how* was invalid.

## Conforming To

POSIX.1-2001.

## Notes

It is not possible to block **SIGKILL** or **SIGSTOP** . Attempts to do so are silently ignored.

Each of the threads in a process has its own signal mask.

A child created via **[fork](https://linux.die.net/man/2/fork)** (2) inherits a copy of its parent's signal mask; the signal mask is preserved across **[execve](https://linux.die.net/man/2/execve)** (2).

If **SIGBUS** , **SIGFPE** , **SIGILL** , or **SIGSEGV** are generated while they are blocked, the result is undefined, unless the signal was generated by **[kill](https://linux.die.net/man/2/kill)** (2), **[sigqueue](https://linux.die.net/man/3/sigqueue)** (3), or **[raise](https://linux.die.net/man/3/raise)** (3).

See **[sigsetops](https://linux.die.net/man/3/sigsetops)** (3) for details on manipulating signal sets.

## See Also

**[kill](https://linux.die.net/man/2/kill)** (2), **[pause](https://linux.die.net/man/2/pause)** (2), **[sigaction](https://linux.die.net/man/2/sigaction)** (2), **[signal](https://linux.die.net/man/2/signal)** (2), **[sigpending](https://linux.die.net/man/2/sigpending)** (2), **[sigsuspend](https://linux.die.net/man/2/sigsuspend)** (2), **[pthread_sigmask](https://linux.die.net/man/3/pthread_sigmask)** (3), **[sigqueue](https://linux.die.net/man/3/sigqueue)** (3), **[sigsetops](https://linux.die.net/man/3/sigsetops)** (3), **[signal](https://linux.die.net/man/7/signal)** (7)

## Referenced By

**[clone](https://linux.die.net/man/2/clone)** (2), **[pth](https://linux.die.net/man/3/pth)** (3), **[rt_sigqueueinfo](https://linux.die.net/man/2/rt_sigqueueinfo)** (2), **[select](https://linux.die.net/man/2/select)** (2), **[select_tut](https://linux.die.net/man/2/select_tut)** (2), **[setcontext](https://linux.die.net/man/2/setcontext)** (2), **[sgetmask](https://linux.die.net/man/2/sgetmask)** (2), **[sigblock](https://linux.die.net/man/2/sigblock)** (2), **[signalfd](https://linux.die.net/man/2/signalfd)** (2), **[sigpause](https://linux.die.net/man/2/sigpause)** (2), **[sigpause](https://linux.die.net/man/3/sigpause)** (3), **[sigset](https://linux.die.net/man/3/sigset)** (3), **[sigtimedwait](https://linux.die.net/man/2/sigtimedwait)** (2), **[sigvec](https://linux.die.net/man/3/sigvec)** (3), **[swapcontext](https://linux.die.net/man/2/swapcontext)** (2), **[swapcontext](https://linux.die.net/man/3/swapcontext)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVKyJR5cP5n16EsAGzOQ4ZFVHV8Lyg4y4JNlpA8gVWnx1PVs5Xn77fldXDWb81uf8XiVKn6JKxMmlgIpkX9SNXYMEOS0qgSKJR1Krn-zDoFykhBFWy19eE1-2xmbEmyvddwySdHUlWFAc5Me5XM7SleX2ZpfMaerm_gkEhzpBsVotu1Pd71hFa9wyuVUaG0sGazb25q5WKlKSp9pJpijWrDSwTjtDhDqP2VEgBKz3tYkD9_NQKlMzJqn_lQqtQI6AKt-FA1W5MQ9ziZgJZX3eXhcZFPrsLKjjHj-ZMvMJNu7QhogibuCEph_oHda5NerR91xCwYF3VApSVMkwi91XuIEfMQGXQpoXvWlUqC_-aWqzXsdYaaT5CjhoG9Dc3cy-WASFJ2_iPs9s2jEPKbrRntiSQXgrMIVU27AoSIbsln_8L2rOw_dj_Q8uwaIekRZJFk2lE4dJ6mRw5b2GJ0q_LcmIW02V0WNFol_lXLVjo6Ur2JzYjDBSK-fht8hPDiCoO-YAibyTdteuND1ng70b7ykmoj-lTWa16rTbgR5tEUWGgD8zqXcTz2Uazy06d5h-BZzyCWvf20H1rLxs_X461OB1HV0Tn1YfzzLMSz2B6eFfRDYcXQ7wU8aoxL89ovW5ks2ymOyzyK7_nI6Bpxx37djfWJj5r_P3c_kJU4d1tOfoTE7L0MXbgpBy37aGe2oP77lp4NHQrNXJxb-MGQczRcE8RH621l46pH17iQpFjDOECmdbNqzQevbhEkmeilj4G5yU94mJfVD8M-mZR6vweIEqJSKns0FqIuvbT6XARQU0j5FiK3oOPICf8Uv8IyDB9RRBIkWjKn8nqsM-zROCBuGAvJJ8rtdeG8JmeNfClV9g0E0inW8Y66ArJlN_dYpkGENfClUVc2FApaX07urZuqdOh7F_dj9m4s1IbVQxnYW7nYZ2Eitdi_P6GaNOwX-Xf6y_8zZodu8gigeV5rpXzpU_E6CvKM5EOLVyDR-t_GMR993AL1VlIQwvviDawzc9WBbzV4u8I_d97UrazChMKoqnmnTPV9XnR-cXfyqIj1RQ7LSDMiGozV6yo4M1qZtJPNeG9AdOZIIQ82b6TGK8eeP9AyVf_M_0tRWMrL7y9P3xR3eBg6gz76QJNNgG1gk4UFHHf4rvrU9YHdlhRl64OQaWdvQ2pYNW52L8B3DeWthx-bERaAOJGY7UflaToarkjXCL1WCvdi9dDgDerhgsMsZQqvZa3WCGFA9gO-HfbTMik_VpLpN4dPOSYSMURHbdVVNAM4d9ndIcPgfZZ_xDkQs6yiiZhWniZaSXrh2YxmWqvBhngNaf2fuId_fzLy-e7YbCy3pcTymrnohHEhKjeA3USQ1s79jc_kgGS6y2DMC-W5uV-duYBAaYFe7TmlV4mkkckOG9UsqfnX-_TDch2uJMuekumq2R1YLMz_gdgn0FhdqDd7IbtbGAAF4hPtk23z-8W1KnAbV3vI2DzajufKFDxlz68Cu1rRguJSg4pKPeCShMcL9KfWsduCWGZn8pzyq9cl29T5GI-AYcJv1RHvc8AXzHtF-2sM6oeBkGvV3DYiAy9UcaOhB5fsbArQDGiCPMEUS-HXPqfdij4ockaPZc08VmBw7LBcd65r61urq-wMmBaGjvE51Et__neF2pAKo5RgQ7JJE_Dk2dHH1k82imG5qJ4T_MRxV9nnPcvJPrG6b864xZ-LXYTYh-0V5Y3EiP2p_cggTWKMbNMhdq4W3Z36O28M7xGuWLsvRwG0uQx6rCDUeyT_g877_A5Fn5YLIzvwTshk3VST_t2Ti2fVdsXpoQ7xO3af54wiB7vgoHgp0qfKRd9fJn5HVlXzSbxjz45leWInmBu85Ibgo8tCVIjqMHTicjm6uTW1NBvL5EJyxdVJOJognGNKiPaKwhOw1jZ3QsicHO1TofFxjOlhYwsAoMXy275ddVrbnliJ7MDRFeUPVJeuGRPQpaWKiuIDmBHb_-OtP-tA3AfwbouSwC0eKO-cA2NSuhPgeV6-ys9ugfc57LAFonLU2pSu0IzUJPAbWEkr1ysFJrKE2TCUmhKbqJbWJKhize63oIl_ER_xxQFSZWKlL-510C-2HjAdVBDPw0jQ03RB5SiWewOaZxG9rvCeo9gzp6bNJcSlm4KXmSvGmhouYShB29eiZpipSm2LCxn6wtUfw7GrIvNrzqwpeMdIepGMjO1gumQqC9VADPNJ8zr3C6u8-1U9nL3_Yi1Pf7KFajdFsczzm2rJ_5_MaO4AVR6wZPwi772etykSsLCU8GLrUXlxHwKvj7vwCXkm4mzkVdcH5NeQGF5ve6TwhyuBxTkD-iJSw3t4sJz2tf-uHBoaXU142fW3HeSOCEPRKjp8EC9XH8RYMXwHxDk390eJHSUsSnwuXMIK3ypRTByiFLFNOEDh3mDr&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTrNsVBT3-0qKO8YcRm-_mTN7SUvnxipCIxsAW2kBG8NDCdJn-ZvMjOH3bsxjyujQXR8XQZYo5UA2TFxfUft4kWEx8iug)