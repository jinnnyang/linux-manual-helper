---
title: "getsid(3): process group ID of session leader - Linux man page"
source: "https://linux.die.net/man/3/getsid"
---

# getsid(3) - Linux man page

## Prolog

This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.

## Name

getsid - get the process group ID of a session leader

## Synopsis

**#include <[unistd.h](https://linux.die.net/include/unistd.h)>  
**

pid_t getsid(pid_t *pid* **);  
**

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">[](https://www.admaster.cc/privacy)[![Draper Average Guard Costs for a 1500 SqFt Home](https://imagesnep.admaster.cc/ML/1dea8a67f728ce0b3b478714106ded5e__scv1__622x368.webp)### Draper Average Guard Costs for a 1500 SqFt HomeHomeBuddy](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=bfe9f22dbda34f42c479570636657d4f&acid=21238&data=Yc1zWw9_c9NTjCGuKjZ-mBaO7q5RWL7FBLcylCex408d0MwAV1NLtypcw4EOhtR132mCh4JIU243aiQcxRgS_OqoU53ZkEivS002J0nBTLNgcK8iUOYA1GaCVrdVFdsgFDfCbQhOuxbXLA-ChKYTrLXCbfinKwxBmlxAb4Wfo3vv_KyhEtlbxN7FLQD27LCwr0uGEd4a816suNAQxtQNvwZD6KkRy51HhHJ72qkj84bVhcYiMPgDgTaBbWGNgc8yaIQ7plz4ylQkLHxiZhl03PRD7d7UVeToBsdjObToY30oOqvmfR3b1pAzIJCF_0-2wnjlq3ylq6vOwFepau9bXfrT5yGhUFFX35l8gTy4k_s_nZ1A9TKVOwYvNGNQjFQd0soXPl2qFGzGxNE-sVub-KZ2ZKYJfAu9Y6yogNKg4oG4RKV332heo35gXnovEOGbqs5vL5g6fIsbE028Vp5_v3bZAHEOt8kojtzDMW6a_3CbZishCnQfffYY_fAnqTARpSJoKyluYgc-tumYcWOWdr_hxY1xv2ikhPfEqUKgEfvrm6NPB8xeiYeS_69wDSQU0hGewi2Ubi6oMwyFe4DL6-8MxrMeppOaTXfNH_lOJe8L-5J1NEnzDByyTnID26GoLnVoYmoXI6IaZ2wLlxIXiat94J1vSrMmWApHuP4PBonUHIF8lMMqAKdQo8E8yPA7HrNZgUY410H5qb6xDlgJhd745niUV5zVzHm6OZbLwfL_Diu8RlUu864yRuv5juxkeEdTxQkAImQi9vRPk8hb8Fw5S17_QuOnECr27YW3XmnUb9euTwugDSjDkXH5J2_yHet2YzuybMXHIH_DEAGbib6dXxdDnhhenqFuyZTgnYBtCcQhGeb9Sp1L6-FBWSq_APU8fr4jsU_Ip96W0f-Wz0R1Pxl9wnK3t4Hx3tBWEZ70DdWBqxZtR3-9j4Kz1YfDf-fNUxshYyVV9hSwAwRxn2MsgxM2EQCBlUHWUzxBw13VNUfHrxIUEnlpx6jGHugiccZ959QVhX9hsrsRzosCtfACY1fh9S0BJnZqka85PrGpt3x_MwP_xoMwwEe0wGSCRsJrBzZC40Z-UlWW1-npvCFzgmHUJ6roitmarpi5biXf9GYibM35FV_qhkFDRSHikuBN8dppnLSOFgtNvJ7jM4QwphEr4T9jzByxR46aqC24WX3EHAjeFrwKHBM8Zq25Y1_O0yukEvEUKZX22QFtJVeHgr0Du9_Bht1IaKkMUWEaNTmzuXyy9V24iHEDShtHBdxhso02tGxdRF7D5vDOyk14e4-opPolA5Q4JiQ1ItRXg3XiNGDCzwcJ7mniOuFON3pNSxg867uQ3RCgqLO4VaAuV0rcqGhPF6Tk2bG5hTGxsVRlwFWP5CUGoKPumyj_sP5y2LZzid2z2-cZQwL4BWG4l89OYZjId0vPGoI8dhmS6ccKVUAbjDFCIUhYYDlxJxiQ14-dK853S800cjKNYkPoM0KDRF-qPNOVkx6VZ86X2FEQlqrG2rHogjyVJ6BPUZ24UHzgk31HjloXIPUJQN7GqiOeQfWQkJvHYV1EWBqq1gCREr3DLn1VAtEoD1dlzyYCPb_jMycbScSWSTrFLymrkURaXXB9ZIdkV96VEvlTp0dP8qifrMtOGf1biwfwOMlcVUvhQ-tLb5SBAX0mIKaE9lbHqxrs9NegROhSx8tTj7rqrOOYmGh2DzbdyXoX1lEeuFJHTC2WHPHoNDHSQZfBvb811TDqC1dPcwYUVAxilE1dnUhH3NYM3TKhNJxmzoINbmGcuIKdYu1j8o5uDzHHEGvnlOn9R2Ga8mqJksA2hBZj7Zac76UgDe0xmO6AV_zGk7uMyxIMoR-l5XjSiTHXHHV6gu4Tk8muIp5wc3e4fTP4f9UkciLSjnxrNlLP1cO2a97UqD4V3WT0VG4HncDGwNmzoDOnLwUd6D53N1ZfFN9tZNX7xbbY7bOinsCAfNA0aBbdoxx0wrhAajTneoJHVc3GepWjS_yK1hla2cUebPojWivv8S08q2l8NK67oio6jfLsfpDP-y5E2i3KCnkUbAzjVldLHXmIxQDEzBvLMqVdWPCLctFxfJgUEZv7&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.030578&tid=82&gprice=Wo3I_UZuqLWpqvOhUwlnUFUHZVE7qyGPQLm2t9ehyhw&campaignid=5079861&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCOAQRTn4CasTPAr_M998P5ICn-QultoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgT8AU_QJWKXq9yMZLps0zoJFp6RXp0oevLv4BfjwZqp5yAYEtnaRRnXcPP-8fispIJAz-NV_Crvk2WSVd6xTXkCvKCgWetvIMr2gBrZuRtgMHxYRXUP9cT4O5obmjjGFQRv5e_Zk4LE6s0-U2nq2K29MYT0B8BgkvHRZ3yfsxRUITsC6c24zRnImKU1zj2FJP8URtspNmiHj4s0braBy0XtFEXnnlx8thBiQWEYDbKmS90j0Fm1gMCjXSI2VaYy0KCsin9Ivv_swwXUIH-Zk9RD-W0PEvGfEzW_HuyodSFQ4kvP9FM7jG1wKlGiOpMNBdAq2H9O9iIoviJEd-7SgoAG8MSumoes7e1DoAYhqAeT2LECqAeU2LECqAeV2LECqAemvhuoB5bYG6gHqpuxAqgH_56xAqgH35-xAqgHrb6xAqgHv9OxAtgHANIILgiAYRABMgiKgoCAgICACDoPgECAwICAgICogAKog5AQSL39wTpYkY6J3siylAP6CwIIAYAMAaoNAlVT6g0TCIi2id7IspQDFT_m_QUdZMApv4gOCdAVAYAXAbIXEBgMKgoxODYyNzc5NjQyUAGqGBcJKVyPwgVw10ASCjE4NjI3Nzk2NDIYAQ%26num%3D1%26sig%3DAOD64_2bDJARusKY7dqPIc1JEUSPsqhJ4Q%26client%3Dca-pub-5823754184406795%26adurl%3D)![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=bfe9f22dbda34f42c479570636657d4f&acid=21238&data=Yi2l5pLKowWuFOFjyTU8f5V1-YshKviN7oemi12vNh3Kdwn7pQ5Mfr_x9050E99uBqphs3ELYcTbBNP2scmz2TMSI3WwHB3rTzHj1ZK6a3oHyPbHbo2FDAW8TPq07l-yuO88P348aVVRu-xx9xAHGdXXUf91ROUe59GupRV1aY_eh5Q_eDUwa_o8Sc5f-OAri1ilPkGXdZ1NRJD0-B49k6HAT061vkYqYKvvuT0Xe9Xr9QlIrlakGARVpDF_ex4-zFWwZ9A6jH6eMHezJ23mhbzJn2Xbl9RqxjpMgaqMYOVz12rd-4wLPIsSPiIsNhKWGWna8j6z5zE64nFB66JaE608cqo2do-28a_2HEoXXaO_hBNPFCOfF4uJfeiexHDlhJZSa2XPtKnKSgW5nCOPRNpYso10b-pPA3vUpHBx9BR79Ii1xPXDfVlp5LhxXs1BMi2pNgaTWLkqh57lqa6_Hy7cExBlsdOtaZV5dG2_M0-8_Tr2s5tux4BJVNyQ8xPIn5FgdRZz04U2XuVmRVfPIzjMuYvOQnPrei5xxs0VsBNCDcO-JB2vnt4PWX0vmxe8XbDVMtojx8J2nJnHScWvEv42zxP7BQYkdozGTqRz8ZiHqP9tt7zN-7mNUq4DziR1RMeoBnr09OMGC9DxdqZz51soIFHrK7nJswLgQ0VJuq01nKjS0wmlHoqFZwyS26EnPfaBEXLjJcW3VtiGDtU2ZevXqS-5OssKK6rQ_VGMtD1QR3w8o5g_z7GbUTUTJSPDDNnU1pfnDH45qtI7S7e9LK8wLfb1MXwRwfcKqXWPkVukhXRwCWNsY5Rpcn9wJmeip3mkPtAhyApWkbKh30vMv6v7yNSsyLqbUvsvJ6jE_7HKj7JnbdUxgIGy7CJ2b7xQ4y2SlDLI7HmvYqTFS5n1Y4EF7vOH24S02pjayXGpIxkPMw_oAJv6Of6BSejJzfLjez-AXkxMzlnMq6-Bp8HlbUMirqwiCm4RIS08dQrwZJplmXnKbh0OOftF0z5sdFY9uqWnMP-FVMi_ipyEMXYCJ0JdDhdAAX0kaxVN3GbOSN-56eEwNeHa5oOKfRzHaigvbDb2vmcy0vcqOrJl64iGK_ZLXFpdHX4NiAMkrrVBM6ygRXCnc3mcmC2_bpUuLFLKEMsu-V4XhryNz-8GG-U6NP5VWzxrZew32bKUkMrjCyOOwIhMoC-7EXKk9rA9oeF-VYWMLHV0-XQSc2ektFDgF2zimgli1fQ2_b2NyjaGy78s27NV5_Q6jHUrGORY97YnHFJGHrrbfpzIkQJMX-RznnMm4Cn9fCoT6ayxZJhCNb5sdG7-YvLzFA5jTST5IYWS2MbgOR4umwF6IzfYCSYTaAmA0QXN5VnNFtfFiA-9U2pgzVtUz2ejbIVi7xUA43TNjXVAfBmoF4g9CKVM6EC9a9XRqq4wZIiYshF05WpyKc2skSUXAfrVVuKEWeiV2yJyZFe3pH7zsMhWFXE6N-lEMKRZwIxSlRE_s2SvEOvzbumJvPmu1Up_Ge08yyhNulloeBdcg2AML8gFEnEDYQ2fcs_M6lpKhp3aymYYYQHYJ3PBKv86H67uHSmT1XhWgCrEuHfLdSV2BcvRlH2BjvF5XYYo6gHjaLt5WtZ68gFzmN9vmGMzQqZ0VbG1AQr11lkelWNM47DAz190qOFKxm5hg-tY5lhkdmIS9UlckdnZv47kwfe4dQLBkiv4ziySha9ha42LUMNFvs0aXvEJhjSoIA&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.030578&tid=82&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRXtxluWeDkdtwi-hXo5mY7S47kxg-stYtvCkVzo3T23iHHhkRbt9KkytExFiMcBRuynkITGYzbOG98QcwiX2MV-UnfTA)

The *getsid* () function shall obtain the process group ID of the process that is the session leader of the process specified by *pid* . If *pid* is ( **pid_t** )0, it specifies the calling process.

## Return Value

Upon successful completion, *getsid* () shall return the process group ID of the session leader of the specified process. Otherwise, it shall return ( **pid_t** )-1 and set *errno* to indicate the error.

## Errors

The *getsid* () function shall fail if:

**EPERM**
: The process specified by *pid* is not in the same session as the calling process, and the implementation does not allow access to the process group ID of the session leader of that process from the calling process.

**ESRCH**
: There is no process with a process ID equal to *pid* .

*The following sections are informative.*

## Examples

None.

## Application Usage

None.

## Rationale

None.

## Future Directions

None.

## See Also

*exec* (), *fork* (), *getpid* (), *getpgid* (), *setpgid* (), *setsid* (), the Base Definitions volume of IEEE Std 1003.1-2001, *<[unistd.h](https://linux.die.net/include/unistd.h)>*

## Copyright

Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1, 2003 Edition, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 6, Copyright © 2001-2003 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at [http://www.opengroup.org/unix/online.html](http://www.opengroup.org/unix/online.html) .