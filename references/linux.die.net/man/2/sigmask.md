---
title: "sigmask(2): change signal mask - Linux man page"
source: "https://linux.die.net/man/2/sigmask"
---

# sigmask(2) - Linux man page

## Name

sigblock, siggetmask, sigsetmask, sigmask - manipulate the signal mask

## Synopsis

**#include <[signal.h](https://linux.die.net/include/signal.h)>**

**int sigblock(int** *mask* **);**

**int siggetmask(void);**

**int sigsetmask(int** *mask* **);**

**int sigmask(int** *signum* **);**

## Description

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWQkHMFgkJ6PR4nKGB4nfAT12jBiJLkT6LB7FeWHVgKF4XEkigMLFoYZ3SWZgi8kQ-ix68PdfgEREIhvpixHoB1qsZomn8xIn9bKnr_L2ZNEAM2bPwOIBqb0q57R9nQzZVOU14V4BD3WH2IfMBiqlLs-jI9SFtgBADNpT38RDcFDYWzpVzmd80Gi5l1AhsJYnqN07hPK4JWkhMX3okfUKyTYRvK23huXWdW-0VQCEc-edyE0beM-kS_vdw3lfRzIcKRuS0g9AEnVroFFR2tRhj-fCMIuk_y3THUYWnEiT7SOCwINT-PB5qDSI3FmXwrNfpOhivx6ETZB_TALNZeRsJYt_jwZ4zIgA0pH76uPxjp5SwhbpZBEgGnu8MpXTqx49cAvGRjWT99hAg4VUHkw3dYVCAWbepxu8xZuuxFbtQu7Eaq-oB9O753i1VH8uuZfz1ZXLPZxhdi3j0UDR51lLsJtRkZV7Q-shc225rqDGReyTDr20V2qH_TcsIau8IbyYviU9MzpDrZ9nx8-fl8omCBxui2MdTFDRWeNdBmkm7MmcjfhTX9A6UlEiIgFMM7JP6-Djb0WbeplLpSIHwsIAp-oM_R18wWUbsPOBqB1RHpO16DrlZD9Wznrs487m0-B0eGDpmTtOAwPahtd8HR0cpZvgEI_99tFKLXOKb1yFBWyZ5Kmge4u4iA6di0jnBKAmfzMiYIwvuzgMGvVo7h0-G9lwfErD6OEELFjsbHnkC-5FJITRDbzzo5v9AT211zpXTcjreQ2rGGTKWRkZMCPSOxI03MBr7FO3k7-sXUMnyzi6VPx_i_jLCIus9PhiZMnn1Ms6uif7EsXHDjeTg1uqINjsleZy4He5Ui0yzPDjInb8QaznCo_748pLw2ShqKEbF9824NPyb7ECeo-xLLTUOMcma7vr4RomM-Xd9qor6gcQgE_OCQv1DpOe8JSxJ4V2PumH1pHCWo0QMtEwRrnFhEkPfTd1N40dyAiFlzUpT4f5-vGOp3XYhOuPN4b2RqqLCe1xynng4p0dABqk1mwRrZTLGoqjim02F08trQJ9aKecKsS4Av9ZkCIRoRiwqjeqxOsF7C4kOl6ss1D7X_Cjl8Ne9jIYTO9ZiYUGlyaVNY02o1M7V4O9GIg3HOksV0mylqW-Gf8Zn77VkGXIDGXBvqmjWnW13pQH5A2BX56N3TWl4UckMiLmd_wgcmUHVB9lHRi98Bpd5apkO6dDpUzyz666q2oDQjyhwMl-Nvl7saDQqwhC0sibhbNpzRecan4aOJkr7KhnPWvgXDSPd__RsKJIcDwHR4xaE4_PaYT0V1jLcy_w8aFAFIGw31HOxVsm6VsdwlIoZh4YS7SVXGjjKZohaqBdva_VwXtP5fxMTU36kg-kRbR5UdwbDrdNmL9eABgzOSri1Ya5LvNLZhMU-FTlDFsfucE6Y8J-09ofaKbZadC3vknsho2F831BiJ2ULrCrtLG2Audx0VvI30Uo-sY842ttLW4ar3BvbNFYAKQJfSUxd6qxqbWEnSG93ETdi2oNyyJ3IgVaa_BVdKB4dxCkRFX8KYhBaAuppEudzLnUo0b68Zq87QFnK1Gh4u0idswqTrlyPhf62wUhWXyH0hxp7ud6xpDMo_i2hVyv2BwIABHakt0Bg3umsSeR8wh-HSN0zXNenZj8XvSWJeHxn6_Gzcgbl1RneAitH_5jkLo9CtJI9fBqTlaFXSymFaetG_D9TA28ETxVEXjngNkPDu641OwYg6gsbVSNnbE4-1zC8h6--rZZf0rZqaqOb-FtNwJj2RLhaadeGuVaIG0dcUBElqHl_glfYfVk0pwoyadKx6_UGIPMgwTcJJ_49IYFETrR4yqI2C52a4ZuUP8uxRbotqVLW_r2osCZ2G1aux0S_6ZNSoqPyuTxw6R8Qw5CzALTv3lPdJTLawT2LDj_TfBMV7my3u0YotUms8mHV_j7CT5dnjM4kjk4mr079PbG6t3pcOOnlgHb9rwSZYyFleu2qq5TDrQpkY3KahY8zYUUFXNfansKGVDTBeMVmU5Nv4eMNwOuJsJT3-jYOyWK-vMaD7Pm6JwvedUZUGKkNUU5HuDsfZiSSk3ANjL8MouM-jdfaZ3WOq3eOwio4A2FYpWcZ4-_qAcyRkDKWQFDarIUQabAU6-gp3w2cJyRlXl_0H-7cUlDNcBtlTWdLSABxvJJqFAfcW37T4jgNI_0LleJ-Vj2S0z4j5IFdxalVJQR-tU848T7x4Q4kHzg-JXvtZj3Tp2WvC61upQuE8TXOYD9kCp_s4V_Dm94aNt6tTqdBlLJJr1EuOR0ixk4pOz27i5b5y78ewFXfGeNwiYhWoySE0y2XzTdkPUYQ2EnhPYJzJ7WYKsPCLmpu3FfDJ51Xnaj-sFOkfHB60g7TkdxIarnsi3Rx6N8zg1Q5tjeVUqdyQWaH0pfulmhxUiQZ1_X_Wk0cABhl0rM__0jFu_w5Jb7oM5SHXFqOJ&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSfe3QvjT7_QCUa5wjrVd7c-wnYK4tPd0soI4fwiv2CNFO1Pvbc8u8AMFv7TdeV_HaatUfyHhkbURjqjo5UVhkZ53z7nw)

This interface is made obsolete by **[sigprocmask](https://linux.die.net/man/2/sigprocmask)** (2).

The **sigblock** system call adds the signals specified in *mask* to the set of signals currently being blocked from delivery.

The **sigsetmask** system call replaces the set of blocked signals totally with a new set specified in *mask* . Signals are blocked if the corresponding bit in *mask* is a 1.

The current set of blocked signals can be obtained using **siggetmask** .

The **sigmask** macro is provided to construct the mask for a given *signum* .

## Return Value

**siggetmask** returns the current set of masked signals.

**sigsetmask** and **sigblock** return the previous set of masked signals.

## Notes

Prototypes for these functions are only available if **_BSD_SOURCE** is defined before the inclusion of any system header file.

It is not possible to block **SIGKILL** or **SIGSTOP** - this restriction is silently imposed by the system.

## Conforming To

4.4BSD. These function calls appeared in BSD 4.3 and are deprecated. Use the POSIX signal facilities for new programs.

## See Also

**[kill](https://linux.die.net/man/2/kill)** (2), **[sigprocmask](https://linux.die.net/man/2/sigprocmask)** (2), **[signal](https://linux.die.net/man/7/signal)** (7)