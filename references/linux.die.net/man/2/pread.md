---
title: pread(2) - Linux man page
source: "https://linux.die.net/man/2/pread"
---

# pread(2) - Linux man page

## Name

pread, pwrite - read from or write to a file descriptor at a given offset

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/4719595567788508527)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CNkvb2coBasuoI5iu0PEPsJKKiASKlqf2hgGswfOMoxWxjPqg5wgQASCHifUBYImLxIT0E6AB7LPywAHIAQKoAwHIA8kEqgTRAU_QgIcJt431RcLE2sMGK6FDMs21Z9sGg7Z-jgqaHjoZ3dMXsnT6WRkq9gDumPjjEZsuXnJ6pW43yV61unt9c4XtvEmyywmQyLvdRHlgFNfnR66E7WNPKswl0zFCMBRg6agcKtveYfwzvVkQq1vd5SCabSr1wd7MTbIeu9jpwWvlWJMxWGhp_JJghCAtPYzhBjmT5vLqI0PcEH8QbgVbAbjrKc5IKyo438wJBzAenrZ2PQeyWsUW1_zWpW730ImDO6eQQscd1ILIROpzBsHX-97LwAT88-aW2QWIBfSi_dFXoAYCgAf8y42_AqgHp8yxAqgH4tixAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYt4P2y52xlAOxCVapuMwZBruYgAoBmAsByAsBogwDkAEBqg0CSlDIDQHqDRMIiv_5y52xlAMVGBc0CB0wiQJB8A0CiA4J2BML0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAEB990ASCjE4NjI3Nzk2NDIYAbIYCRICqlMYAiIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMIi_n5y52xlAMVGBc0CB0wiQJBEAEYASAAEgLq9PD_BwE&num=1&cid=CAQSiAIABaugfUP9mx3UeynPBJ2bYVL8JrIoheQXfUIt9hLWsuxPS33Pm0XjClC-qedal8BkSG8ndaEUK7zEZZE9BCBGYXsheapB76B-i4kL9zK8y13u28gnEXttxM4GixJH5uRaBrxI-oVII5d8TS3dRNCglIy-nLKx4ocifMecya56CfvidJr14CQJbsYM0nYdq-CGUABtDQ0ULZ8IEG3_KqS4EH0aX9RitSbxb4DIQzXKyU4SMFnYFNzmU-hQMviF7vHol7nOFKpgzYFz7nmWOStX6C2unR_J4qtQpbeKmQpN1Eg0qLkcIeWbosl83gas8K52-G0RmdJwVIrjKoMaHm_1Zcrz6qjxVGoYAQ&sig=AOD64_21idlcHGWcFap43UqUTs5TVRkz-Q&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D195737270780%26utm_campaign%3D23525806452%26utm_content%3D805209125162%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(martarts)_tm1(martarts)_tm2(taichi)%26utm_adname%3DTaiChiQ5CLV2_v10_cYM_dYM_pic_MM_tm1(martarts)_tm2(taichi)_len_p(google)_aS_gM_300x250_29-12-25%26gad_source%3D5%26gad_campaignid%3D23525806452%26gclid%3DEAIaIQobChMIi_n5y52xlAMVGBc0CB0wiQJBEAEYASAAEgLq9PD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXWam_1CLFDhtoD5_h0gmthGt_T37aUsZd4VxzuCuqGOT-4g_Wqe5OnnVlQ_B9osFm2jO5kmzrThFgCOGvP9Em7KWTlUelXNVs4M_7IhTELgDUgbM1DCad6FQPwRj7VyLN0K28WDA6asWtRoXzzZFB7Yh1YEdHr6BJl8jBrv9J5NLNfOWSdw8g6HOZiWN-bXa1DUlqaL-4oZxLu2fHTxcUX_iU7G1YHO-YFxZi0DyCy7YRHF4x3u2_6sA7Rx7T2Zgu4cC5kkkJfaRaDprZLHUisWWOsBWmRuccVtPs1YyEzbjoci9ts1EByz3vTpFw287MFidu-opR3m0R15J_wD5e8J9yOF8NiMzrOpNgZYqk6R-utnk7BiObRnT_9H-W_3aA2BS3aMXAxqaOPDV3k9ViaLV07COJBUAyEyFPBwK3tS1dM8U37f-n1FRvu1S6ylm5q3AAtQmkMDBlF9Q3EQV9b6BWqEOduKIn5Im9d3HNhblLCffRO_nXzBUMc_GNN-GXkr3Y17p8RhVb5BThnyrwvFB3s6DO723mk7Ym0in0bU-gQVU0ueiwGbke416cvD-K0DTafjwHNZ3_Pimm8ItcfsuONSF1vU2HdYo1C0NuwptHCVtgijoL2ZUvEGLm3Inennp7sW_gQkJcSr8NHqgJILKHhbOcePv5VwA3cq_PXGQ8z9mUWmk5Hx6gNdmW0IKQPzJ80xgLWMNOmQQcVyTL9m8eccS6ardyy6szPbt2mUCd7HBsmg0hTQrskt-9VtbYsu8JJL3ZEMPBWCWdcU9XpCTbMmIPbm3lxugH_-tMvDi6KWmq2OWfY8WuFtXH0gFj8l4q5rTVWkjuYaOhDtvqbfhHyowMF4OQRuAdATIfmQ71XxsmJgOZZGRbmpEVo9DW7xA-ERmqzvhVW0UxcH7kM024zD1idSWZjNhE6a_QShGmc1PEOqsrnZbSz7WwhGKMkMo78jEt3V4M_arHfUhtKXqf5Au5uniG3vBEEltQ2DCmM3yNhLLlYLVFKu4mTL4HC12BFtrXO1ZR7Rgk55shb5fRvElMaFIb-WZMbBseL_om4oklXrJzlb3KGyZdAVQOUqp5XfHUFs4IcToXjAJrN3v_uCQS5TGcy1RqAaiqegINU7Wch9l8Iw9CkoLfPw-qSIXAPYDqlQPO72CY1BT1xXucI02SE0Pa0S8_xlFNXG8u_HZX_Pk9scd8gX-QsCzVZsms5wUXhRdXY17cFvszVCTxd7nveae5pP5NwdC5Cc1-o48Yg1nnkHrGuLELSlqzMGmDNPw0bVsCnNh8_4tLmGsfaiyPfbh3BLPKIeNZG_HfX1WOh-o7ay1_a-JpLlY2z8cOBGWoEFNhPkKMac6S8MmN41MLf0yI_9viPT8x4oKZFR6sLiFGoZRcTamtO4PbpNfBbDb6F7PwJOu75LEIEpCQQpxv_DiQxhq7gRIppyjOOVEvfrtsobICOufTYYCxUSGjYSv380CgZO8B2bW8_cvwdV6EYQUL21ImUPcRHVeSfLhA6mWKCwmU1jidhmUc3ED_gqWhgHzzdicGhVMGhzpYQpf-cctU9kp8IUq6HnoAkB8v6sJx___TbjyAh6g4YaXz173u_EOv-WILLAIS1_V4kFPKgWrjn5CNQkfwtX1ijzW80H4K5O9Cn-z88EZq9crbSspWJMx91NVwHI66dvySC1z9ltL3g_4dEE8Glzy0AtH8HT81fjbNDytwqrRyDCwwylqOZTQsBMh1Vx35Bf_hdJ7G9hMg3pIFI4_wK-_BMWFDb02oheY-jDutBjxdD3DmaEZiM9e17ltv-A88VY3PKOB6yAXh0NhnJOXaK2XRmiX5HtOFBrcoKW2IAhmsLB22RUDFy2cpEJalWWp0Xt2RIAlyFtxuNBV-tWSANEyOX08w50TbRCo0VB2AbqPblKNU02BL6SHVSXhYs0HkWFjq9As_745-q6Sb-SQp_9iMdwm5m__RPS5BjQvcSLOISBAEQSJgZAobH6M9IWYTYtIrEv0E_GwsC4TjeS_XGwOTEyvJmrJaZfUfpZjnysOi1NuhDketiA3IIYKpLrQjaSL-fSQhvZ7IhdiNwBV1MTz_dinJvXiTnVW_cUpfaurvv49rq4SnA7vT4hpixPtOSkcuZdoKvwmrnK587nzRR7e32mR-BlvghBqeSeL4pSSn5168bWw94V5Zxy6soymc3H_jhMeK1-JLwNksvbSEm_85tntdzNXszEff9lBfhcgh9D6PhrPsy4RauXsbgLgsaTAd0TaquGAXJQ0Y-eXcCF3C-YBFmgcbgAuNVtXck-0k_Q_pv1ttGklBuLXD4MCnUht1-0zC2g6lYZTJXL3VwauFMAmiB7j5JX4EA_WskL81b4Biu8KvfDqhAYi16IweXi5Y0w76NopZ2_7PYJUnGsysNr1kTdH0HbjmCPKxh0OZ5tV25BXUBR4qTxYndh9CRW6x9mJ3jAORGi1QM68ocLC1EBi1WPAzk_nUfITFO4cCn_kLfbNb6_7j5cdBwuvI-QXoB3r0YR-6ioRWJ2J40Q0GeOZe86pizezu3T9yC1r4jLTQwRM4onUswIM5jfp61l2E4MPgS7ik6PBmJQESXnXGD_yLbmx8ZDDFoB5s3loxCEsRmf0jP39gXqGlORYqo3xLLcosBw_gro4ntwYYBUFysWO7xze0RbZITtcNtN2qQC2_pfLYkaDmNNrAaz59Or7cJ3VCyL6hJGJfAn_l6Wg5_9o45r7CQJNeocgQxydWa3u1IcFFtbCCq_e5PtlbPRh91LZcauVWjP4xlIUdzuW87p4KX65be27f_jd7f8V6g_Zq_eAMaCnQdpNFPiGs&opi=122715837)

**#include <[unistd.h](https://linux.die.net/include/unistd.h)>**

**ssize_t pread(int** *fd* **, void *** *buf* **, size_t** *count* **, off_t** *offset* **);**

**ssize_t pwrite(int** *fd* **, const void *** *buf* **, size_t** *count* **, off_t** *offset* **);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**pread** (), **pwrite** ():
: _XOPEN_SOURCE >= 500  
  || /* Since glibc 2.12: */ _POSIX_C_SOURCE >= 200809L

## Description

**pread** () reads up to *count* bytes from file descriptor *fd* at offset *offset* (from the start of the file) into the buffer starting at *buf* . The file offset is not changed.

**pwrite** () writes up to *count* bytes from the buffer starting at *buf* to the file descriptor *fd* at offset *offset* . The file offset is not changed.

The file referenced by *fd* must be capable of seeking.

## Return Value

On success, the number of bytes read or written is returned (zero indicates that nothing was written, in the case of **pwrite** (), or end of file, in the case of **pread** ()), or -1 on error, in which case *errno* is set to indicate the error.

## Errors

**pread** () can fail and set *errno* to any error specified for **[read](https://linux.die.net/man/2/read)** (2) or **[lseek](https://linux.die.net/man/2/lseek)** (2). **pwrite** () can fail and set *errno* to any error specified for **[write](https://linux.die.net/man/2/write)** (2) or **[lseek](https://linux.die.net/man/2/lseek)** (2).

## Versions

The **pread** () and **pwrite** () system calls were added to Linux in version 2.1.60; the entries in the i386 system call table were added in 2.1.69. C library support (including emulation using **[lseek](https://linux.die.net/man/2/lseek)** (2) on older kernels without the system calls) was added in glibc 2.1.

## Conforming To

POSIX.1-2001.

## Notes

On Linux, the underlying system calls were renamed in kernel 2.6: **pread** () became **pread64** (), and **pwrite** () became **pwrite64** (). The system call numbers remained the same. The glibc **pread** () and **pwrite** () wrapper functions transparently deal with the change.

## Bugs

POSIX requires that opening a file with the **O_APPEND** flag should have no affect on the location at which **pwrite** () writes data. However, on Linux, if a file is opened with **O_APPEND** , **pwrite** () appends data to the end of the file, regardless of the value of *offset* .

## See Also

**[lseek](https://linux.die.net/man/2/lseek)** (2), **[read](https://linux.die.net/man/2/read)** (2), **[readv](https://linux.die.net/man/2/readv)** (2), **[write](https://linux.die.net/man/2/write)** (2)

## Referenced By

**[cpuid](https://linux.die.net/man/4/cpuid)** (4), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_pread](https://linux.die.net/man/3/explain_pread)** (3), **[explain_pread_or_die](https://linux.die.net/man/3/explain_pread_or_die)** (3), **[fio](https://linux.die.net/man/1/fio)** (1), **[guestfish](https://linux.die.net/man/1/guestfish)** (1), **[guestfs](https://linux.die.net/man/3/guestfs)** (3), **[socket](https://linux.die.net/man/7/socket)** (7), **[spufs](https://linux.die.net/man/2/spufs)** (2), **[spufs](https://linux.die.net/man/7/spufs)** (7), **[writev](https://linux.die.net/man/2/writev)** (2), **[xfs_io](https://linux.die.net/man/8/xfs_io)** (8)