---
title: "syscall(2): indirect system call - Linux man page"
source: "https://linux.die.net/man/2/syscall"
---

# syscall(2) - Linux man page

## Name

syscall - indirect system call

## Synopsis

```
#define _GNU_SOURCE         /* See  feature_test_macros (7) */#include <unistd.h>#include
<sys/syscall.h>   /* For SYS_xxx definitions */int syscall(int number, ...);
```

## Description

**syscall** () is a small library function that invokes the system call whose assembly language interface has the specified *number* with the specified arguments. Employing **syscall** () is useful, for example, when invoking a system call that has no wrapper function in the C library.

**syscall** () saves CPU registers before making the system call, restores the registers upon return from the system call, and stores any error code returned by the system call in ***[errno](https://linux.die.net/man/3/errno)** (3)* if an error occurs.

Symbolic constants for system call numbers can be found in the header file *<[sys/syscall.h](https://linux.die.net/include/sys/syscall.h)>* .

## Return Value

The return value is defined by the system call being invoked. In general, a 0 return value indicates success. A -1 return value indicates an error, and an error code is stored in *errno* .

## Notes

**syscall** () first appeared in 4BSD.

## Example

```
#define _GNU_SOURCE
#include <unistd.h>
#include <sys/syscall.h>
#include <sys/types.h>
int
main(int argc, char *argv[])
{
    pid_t tid;
    tid = syscall(SYS_gettid);
    tid = syscall(SYS_tgkill, getpid(), tid);
}
```

## See Also

**[_syscall](https://linux.die.net/man/2/_syscall)** (2), ***[intro](https://linux.die.net/man/2/intro)** (2)* , ***[syscalls](https://linux.die.net/man/2/syscalls)** (2)*

## Referenced By

**[_llseek](https://linux.die.net/man/2/_llseek)** (2), **[delete_module](https://linux.die.net/man/2/delete_module)** (2), **[get_robust_list](https://linux.die.net/man/2/get_robust_list)** (2), **[get_thread_area](https://linux.die.net/man/2/get_thread_area)** (2), **[getcpu](https://linux.die.net/man/2/getcpu)** (2), **[getdents](https://linux.die.net/man/2/getdents)** (2), **[getpid](https://linux.die.net/man/2/getpid)** (2), **[gettid](https://linux.die.net/man/2/gettid)** (2), **[getunwind](https://linux.die.net/man/2/getunwind)** (2), **[init_module](https://linux.die.net/man/2/init_module)** (2), **[io_cancel](https://linux.die.net/man/2/io_cancel)** (2), **[io_destroy](https://linux.die.net/man/2/io_destroy)** (2), **[io_getevents](https://linux.die.net/man/2/io_getevents)** (2), **[io_setup](https://linux.die.net/man/2/io_setup)** (2), **[io_submit](https://linux.die.net/man/2/io_submit)** (2), **[ioprio_set](https://linux.die.net/man/2/ioprio_set)** (2), **[kcmp](https://linux.die.net/man/2/kcmp)** (2), **[kexec_load](https://linux.die.net/man/2/kexec_load)** (2), **[modify_ldt](https://linux.die.net/man/2/modify_ldt)** (2), **[mq_getsetattr](https://linux.die.net/man/2/mq_getsetattr)** (2), **[perf_event_open](https://linux.die.net/man/2/perf_event_open)** (2), **[perfmonctl](https://linux.die.net/man/2/perfmonctl)** (2), **[pivot_root](https://linux.die.net/man/2/pivot_root)** (2), **[pth](https://linux.die.net/man/3/pth)** (3), **[query_module](https://linux.die.net/man/2/query_module)** (2), **[readdir](https://linux.die.net/man/2/readdir)** (2), **[rt_sigqueueinfo](https://linux.die.net/man/2/rt_sigqueueinfo)** (2), **[s390_runtime_instr](https://linux.die.net/man/2/s390_runtime_instr)** (2), **[set_thread_area](https://linux.die.net/man/2/set_thread_area)** (2), **[sgetmask](https://linux.die.net/man/2/sgetmask)** (2), **[spu_create](https://linux.die.net/man/2/spu_create)** (2), **[spu_run](https://linux.die.net/man/2/spu_run)** (2), **[subpage_prot](https://linux.die.net/man/2/subpage_prot)** (2), **[sysctl](https://linux.die.net/man/2/sysctl)** (2), **[tgkill](https://linux.die.net/man/2/tgkill)** (2) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXDYicvfisC8xTMFlB2DbFpMEDkVPRZRnx3Bp8yrZFYWN-gJwhdVvbMtqvjKYKho90ykmben7t3n-PAEBi6tb7hUZ0SQw9hg2kxiAJKqyoSCROChODATHiS7eEGwoi6axDQuakfiG0-T5r4vHnnCBcA1JHTvqumAuN5aSgJtz2srLCz8ZgFMRxW10ex7VxgH3aWGE5srqgPcOgGCNQBbjjsXXM7BtH1CWfxi89ynwUltBEppGG1BDpudxRK_KvvcUiayJYk9sfpiEIdkCkr4vc83xIBqQfjAdAQOXaI1a0tXvIkBdMuw-ymIF16yec6sh0ijwkj92n1QnrTvG_SedsgAjCe0N0YXxXO4E1t16mzMANVPbuBSjxaP69IDCU71Zy0El2a5l3YKy3lbJBKUrUb32nSZlsQPoN4D-jUhou2oFZX3wB_hUiqfsRErCtVlwGdIKQ_Gpp6ihZFp15WtAVSBwc2IkUNPBGKiTOMWVcHNRKICt1jpETXdK9bmkDcvkoy3wgOCKHK02JwA59F544uCMMrBEpyKgqtQbcsYlXsU6i51IlBfG6IQVvZexRZbNLbmtTgcvkI8YZYCi3KNrH7lcqrTP63mfCtG7bjsgUd8wRgl6Icy7LCnmful00qzIHqVm5mnGyFATZCw-HE_Y93iaelWV4_g34VECVTfAQGq7X7eJ1W__FaXrJOa6fSz8CWYUTydjyyU-apPtU2Uyaw66yxxeoKEhcXmzFr3fMsTnLCV0j2R0ZBy7OImrmzByz4bUpsbrRJcKdaGr93eJbkaO8kTdjgG6Mcz4UNJvHZIKeaUd5lItBs0e_WndLcRuo41mF2jyO-tPfTxhtrSAUsmdQNPn-FRoPIUbBq6_H2WExlx-QESHpPT9Fn-oro4PZQRM2SrDnVZPP9l7vq-OMllwcoLlyNJqnsLf9flbWCLZ9hAQGV7G5CDxi5wpBVlP6SuM67_2ygnA87xrfhMGbYtBrEWjnGswOqGAgbMHRcJw_HogySJCX4HgtIh919-gfH9LLRzKGY-nKF96ZCV8rw8RHj4llzruspmGwgFhpaDlvafvedxg5gVf231lC6-LkHRc6lXXStTod8KsrKUgsqteq_KMYhWV2RoSE925WfjRpOnV9KECF7yje7czUErBI0a2Rk_8Tqh4-w6YPyn92PoF273k6nXiYs2u-nrV_1UsNR5p10LRAnVBSIEh9cRqyd0Jav76NrAAsalKkNTqDXHXI7mfZv_Z9E4RGmCwz5TWCkvjEu7FGOlYrTCU5euTL-sBJ2y6GHFI4U8xkiTFO3cfNGYal8VF4tIRz7QvFRpZTgRNOTtRAPGpTaktTmPx4Ej1XxJSmpPLGi1k4evPEMSi4VFQ3c4UdbrKsux4Srl1GNzvvS_aM5CxrmpmGOZnkGiSsRAolsVZk70wOimGRN_tIllJBimBbVKPWZEDMJnD6JMK7zR2y3HbIAXVaZwYw43CvUkiUrSY9G3QjOdmFBooSTL0etZHjKgs6_6v_sQ08STTxt-Lj-Y79b1IB0TMngi0gVdhX4wo9wmMF74hqJJZg8BMRGCMtqspxiDa92-6gEySJ6KOMazIfg8oeAhQL3_xi8nyA_CjFEI4ZUFCVhsC2i1pdkqX78KzFhpOCgErsaEv0Q1w8nlzbwOMbvFEt3e2-0M6WvmWpmmn06mEddl0TLCNhYcxSGbG-Bll4fd_vsDp-T3_AL6ifQdTkUlKBSN6IemORn8uAwJQdHsvqUtdz84A4-urTL747xWD5h6OylBbNyVpotBNiOvJGzXJOcQC-Fz3hEZvtjPk4OGfSI_3xb8HVAMoZYt1Qu-c3e7Jwa6dpriPBvZ4QeG-Lh8hTWGlq5Z63duewoL2_hsznrNbYaZakEnTB-VjL_JXTK5z3o_UQX9usCwrVKIbT5kX1drm-GnX6yH0guPelH3UXyznkAnJeivU9yESQR6HM-ujNHW7d1KbVvaYmPY-MIcsCD6KPlKE26e0aeGfvWK7nc8tSZM6We6x_ivYdBCT_7bPTnQ7ePrncqD68dKow26983vbrJVxpb7T_fjFpOxD5TyRFsC5iobSvP1_ryKZCJOWAj0mRk3gaXyZ3o0VLfMC8jRQnqsA_N8SEoElSzsCrb0qo7DemH3HTz2LTFJIiSOnTryaelvW1tEHjLW_dolg5pLe7JEnBp_n5clgiuePAiMCd_EjKi5xbO9-5ftguQmOEqlT-yblikN8lfmQyqEd1n7ijvPPFAzqtYyQtpcXjeQKyvNxG4RXdi1wHUWe1H1uF6QkemcMFd3MJZ_vy8Lc_wpR_cgRZ6w_1CaO_CLU9Z5m3azUeLeY7EIPYnWHj2mGlX_E14Uq6haawlm0KffJMTlsfV1Xe8j5R8CQ_V&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRR295BeIlg5KobdG-qeipkgKHXM9mx7Wx8uaTj51OWPJ8xGnnUi_ICUZp3uC8-n_bbafTkpgsuXTtFq0jQT873-oSuNg)