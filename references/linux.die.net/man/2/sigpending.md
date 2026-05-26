---
title: "sigpending(2): examine pending signals - Linux man page"
source: "https://linux.die.net/man/2/sigpending"
---

# sigpending(2) - Linux man page

## Name

sigpending - examine pending signals

## Synopsis

**#include <[signal.h](https://linux.die.net/include/signal.h)>**

**int sigpending(sigset_t *** *set* **);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**sigpending** (): _POSIX_C_SOURCE >= 1 || _XOPEN_SOURCE || _POSIX_SOURCE

## Description

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskV7iesY-j-XOnXXLH8EqBP81m4BEcJWQ6fpuMW0Cxo9cwj2WCiq1ZvReZfAptKTGFUHBQdXHMk6bNIrZ2j7NF5L4PtffMwB97QJhPtd_2QF3zcIWlp9Lj6xea4EFkbkWfmS2BOWZnGK9sZ2JJmkkTmonoY33p3D2JdapbtmMDa-7luqCcRaiyyDdLv08dy8lNe9f8z117b464NZcPWvrnZERA63he-2jdSK8PTcOBiXDAPpr59gtQ8wYfQpPWVRx7B7K6MZ8Rh2r3CK9ddJEtQu_ry-ZTrqMe0JcsQw1DodGkSYj6KUfja7ETOfbpHN-3gWAlnJypRHKkg7lIM4dI-pnApbFVW1DB1A11Lhg2HsREcWmai6x2NJ_ryZV3TTWPve4A9DrbSOfSeecJ0qz4B3yuQxoPjbvlBKyDFhfdLD8_uhfww04ojPI5eVAQhP693DDMDncp-pHBUIN04MTs7F7dgKZuahYBbPNbmNYTK4vhNNRXK06MwPCGvYYFgTaFih6NTF078voCugKCuXg6EWhvH-LhPhA1MeRYmANhjWSrzGECT7j24UDDJoYNL1QBNKElmUJmCX_M_7_Alc5Hh684cHF1zArQZJCbDyqvu-HcdTuQBcGlMjff8Ass30TU5O6gS9vj81hFYRKXwbvgs62iwmn_EvnYTylM13JH3dg_EG6DjnG16nLfMRYajSaVH9LmWWr0ug2nUgHfinLAD8P4GYHWEY86Be4H63lnR1z_DRBw4uH76KWcF8XdTiX6FzkQAkeydAFd1tcgJ-BWKP69_foU8edCD-DdcVwo962fSaF6kIX10AFdzxWnthRhOszRX2tQHCgN87gxdd-6RsxZBtaQW6rNar5YS0UhE5Rp5gFJB3wu1j2r8F1VLhnHh70owmFYfU_qtMEuURXFx-rVLYub5YfYE3g8nCvtS--KuQbpoYWF8JQ9hg0ZMCbN4FEEIz5Wr_7JDGfo8gf_7kwwkB0n12EQ0cb1RKVtxayh5BOOPY1CYigbwSt_WAb7RPKoJL_v5IVVy_EZ18FaklXbMMkT6bVDmwvJvs49R7siURCEGvenWt7GJj415WX4X48YOIaAIU156uYBsNLtp88_RvTwOMgiFTe9IgTaeJSgyKizOi7Z8UwjAXC8O3vs4Z9f7rTWedrCtydvrgELmIenoz17p0VfrLlzlXAt_fJqgrd0EdywveDrwuQbO-3SDihvPuvx3IsImXXOGkBGrp1d8kJCi6kmIobEXCDHLXd01iFr5_ZhTmzKQj57i3P3sK4J3BSRVgiFJ8VVkFzlBUGKEIPW-R4UuuzUD8WIqXUrXWLVUt_8CDyy8Fg4HIQuzd-qk8dwLvL3YXXwAl4UUAfVWx0rqY99a0l0ywDK8CYHwLgC8clkxA0AqQQX3n46gpVSpF0JiuiSwG70JddJkXeMBMpz0DcqQJlIubb9yFj_IHCfYEZ8XPrvPgJryaNhH0Bgd5HF7YBjGWing8aM-3SSse3nS1Cg4R4fH_l9_FKwJdWHRw2VByHpt9c2zon4gLT6zqT8ASi3QN5VsUsneISV-v4WMfJ9gky2gVweYO8cXu9IJrJvCf-2mZzCQayU0shNyhLDqqWmXxXa22Oz52ysdVN4dZ1TtCT0Fbjv8ALPr-LiAuM_6-qk8bnoG09CRm2JMZ0qAmpDrT5RU4qPIk4p0ESNebzykeRM8HiewVxVm6idTWqGlrlO2Kp7l5VTcEs0lD3woUXLF2E839DeywLPZDmaiOJxpGMPy8xkK8LUrE9QNO58cjAt_nyWnYkwFxAKb0R_RKLwWZ9dUJ_y7AEnSotqIhOiqxiWmWrGqZSpzRl81RyemZXgx40ZMAc9SWZ95NtgP9c39z9SlRUfdDWjn_AQXSnTVMG9I6C9ARP35DB-B-sDbh54Ghkn7zeZtsAZd9UE_OImSYH8GusBKvS1IqBFEnUf_jK6RBP5hvlllamQ2Onx9xyA-OSJZ-SjuEqCCw6umOGvFI5w1te_NVSdI3ajX-hYRE0m3NZBTKdrvd5AlmzP4qMF0O1k8cga5rL56E0uhsUiwwb4hAJ_ro761jCdFnkCoILKxEj_XhengYrl9CXk69xkZohy1c7hlYVmFCJ7DLWU0wYy9kfUeQJfpH4VYUHzyWKAMi5zHy-y1s8U5qom0B5EYc1Qdeb_6NUJjgizC5KbDZ0SYa4u6IJptslGLoeQGdxUnFa3lXCPvb2zx-Q7GtMWuaEkiNs0ompha1q1HvTgO70PfygEd3K0NPg5GHiT8vXRTva9ak865bdlNAqfA-bfKxB8cAwrptCM-hPIF0wHQbkni2ebBWBQ68LUjbRg1KIExImU1F-PwXoXibQbtlFSNo3Gq24GpUNNVtje2fNKL4fxz9oL1knRCoVU1_KAgpLQMsb_tvNPoYaaa8ucsAOw&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSEDFwSbQXRnZYhoumodvCc_pbltlBysJFtAZO9aAg5nj80ADibLfIl7iJorEC0m5Ngsw0ggrcnyoxqZG7xjJ1n8bDemw)

**sigpending** () returns the set of signals that are pending for delivery to the calling thread (i.e., the signals which have been raised while blocked). The mask of pending signals is returned in *set* .

## Return Value

**sigpending** () returns 0 on success and -1 on error.

## Errors

**EFAULT**

*set* points to memory which is not a valid part of the process address space.

## Conforming To

POSIX.1-2001.

## Notes

See **[sigsetops](https://linux.die.net/man/3/sigsetops)** (3) for details on manipulating signal sets.

The set of signals that is pending for a thread is the union of the set of signals that is pending for that thread and the set of signals that is pending for the process as a whole; see **[signal](https://linux.die.net/man/7/signal)** (7).

A child created via **[fork](https://linux.die.net/man/2/fork)** (2) initially has an empty pending signal set; the pending signal set is preserved across an **[execve](https://linux.die.net/man/2/execve)** (2).

## Bugs

In versions of glibc up to and including 2.2.1, there is a bug in the wrapper function for **sigpending** () which means that information about pending real-time signals is not correctly returned.

## See Also

**[kill](https://linux.die.net/man/2/kill)** (2), **[sigaction](https://linux.die.net/man/2/sigaction)** (2), **[signal](https://linux.die.net/man/2/signal)** (2), **[sigprocmask](https://linux.die.net/man/2/sigprocmask)** (2), **[sigsuspend](https://linux.die.net/man/2/sigsuspend)** (2), **[sigsetops](https://linux.die.net/man/3/sigsetops)** (3), **[signal](https://linux.die.net/man/7/signal)** (7)

## Referenced By

**[clone](https://linux.die.net/man/2/clone)** (2), **[pthread_create](https://linux.die.net/man/3/pthread_create)** (3), **[pthread_kill](https://linux.die.net/man/3/pthread_kill)** (3), **[pthread_sigmask](https://linux.die.net/man/3/pthread_sigmask)** (3), **[sigtimedwait](https://linux.die.net/man/2/sigtimedwait)** (2), **[sigwait](https://linux.die.net/man/3/sigwait)** (3)