---
title: sysinfo(2) - Linux man page
source: "https://linux.die.net/man/2/sysinfo"
---

# sysinfo(2) - Linux man page

## Name

sysinfo - returns information on overall system statistics

## Synopsis

**#include <[sys/sysinfo.h](https://linux.die.net/include/sys/sysinfo.h)>**

**int sysinfo(struct sysinfo *** *info* **);**

## Description

Until Linux 2.3.16, **sysinfo** () used to return information in the following structure:

```
struct sysinfo {
    long uptime;             /* Seconds since boot */
    unsigned long loads[3];  /* 1, 5, and 15 minute load averages */
    unsigned long totalram;  /* Total usable main memory size */
    unsigned long freeram;   /* Available memory size */
    unsigned long sharedram; /* Amount of shared memory */
    unsigned long bufferram; /* Memory used by buffers */
    unsigned long totalswap; /* Total swap space size */
    unsigned long freeswap;  /* swap space still available */
    unsigned short procs;    /* Number of current processes */
    char _f[22];             /* Pads structure to 64 bytes */
};
```

and the sizes were given in bytes.

Since Linux 2.3.23 (i386), 2.3.48 (all architectures) the structure is:

```
struct sysinfo {
    long uptime;             /* Seconds since boot */
    unsigned long loads[3];  /* 1, 5, and 15 minute load averages */
    unsigned long totalram;  /* Total usable main memory size */
    unsigned long freeram;   /* Available memory size */
    unsigned long sharedram; /* Amount of shared memory */
    unsigned long bufferram; /* Memory used by buffers */
    unsigned long totalswap; /* Total swap space size */
    unsigned long freeswap;  /* swap space still available */
    unsigned short procs;    /* Number of current processes */
    unsigned long totalhigh; /* Total high memory size */
    unsigned long freehigh;  /* Available high memory size */
    unsigned int mem_unit;   /* Memory unit size in bytes */
    char _f[20-2*sizeof(long)-sizeof(int)]; /* Padding to 64 bytes */
};
```

and the sizes are given as multiples of *mem_unit* bytes.

**sysinfo** () provides a simple way of getting overall system statistics. This is more portable than reading */dev/kmem* .

## Return Value

On success, zero is returned. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EFAULT**

pointer to *struct sysinfo* is invalid

## Conforming To

This function is Linux-specific, and should not be used in programs intended to be portable.

The Linux kernel has a **sysinfo** () system call since 0.98.pl6. Linux libc contains a **sysinfo** () routine since 5.3.5, and glibc has one since 1.90.

## See Also

**[proc](https://linux.die.net/man/5/proc)** (5)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUV0NJNzvXgBtStnXk0gad10hn7SYEWdyDJ5Fa8Nc3bQH3gFxRc-7oBj4TSuM-enfPXW8BrQrlTRry3gOMhSZ3j7-8vDdv21MJ-05utkE6uL15pHAQuUpSMnSSatolrlxi72DZui4JJIjIxcq1pOwn8_7FFosDSuuaVqPdw9X_4kmsrswi3ZXsF7UlJJpma2i5xMDAF927FEWqxhNr1zv-MZem3FZQBCJNEfWn1cQzWJ333-EtPYoh5CpX2-ArSfGDhaXurj6ywbXbuU9oehpIq0nSJlrOxDT5H-ky_bRu2DK_cmz1lClrI7lxBbx9uRhMRyMOZeVfuofUlUQi_O9bV6k633hHhwg-TTGsbO0Iyq3JwAlDtgPP08EIPlDpBAP1Tx2NerhKrSilm7H1yOby3YrlVhKK5XvKvC1hD0eDYfByqGEX7QAcoSxQ5l5cPCecqRxCpSMiiguKhxjxHYRmBN3RMcB2fFo850xdLM2iFGJsqp_ZBzjvDh8sU4DpPRBJsrkwY92CpAR7Wtqt3ZSIyO4jwB3qUnt50F3piPJbVBe4aD6DJ7rYnCZQLjWvhQCEUrTEpeAW33yO7ib9zvt_GD8hqu5Ei_MLq7_gA-Kha9rnwpqcuUzJZDbFi6gO5GjCPg8rJclK8Uk6s19txPW1-T6s8oYzKybyGUCqRd5tpNA_Kvfw1xLhFLbE_fSSqomqHYvtzgiCsn3ms-vZ9ErR-8ZKkbXdgYLMs3iWlIBp_sC4QLSxcrSdyVbyzfgAQaaVzLRqHc5EYfYKli-MQdLWUT90NbAQck_rYx97X9O4S5hw0oBfVB3hiGtJfoc_-0emR_1acvS8iMS8Jl-1sYEn4M39_n5u6rdbcqcry7j-1yec-sS6E2t6nRaP7sMWq1V68hbyiDFv-yji2L60rdvihyzdo8nwYv8NQAcQJEt41cuZd-b48rtnCxDT-viGipU1pkSNmfb5C8BezPpLNkX1-cpmjNW9HkeAVmauiq2cn95r_7dr1o3l7kuDGSc_ShE_0KLU-XGYe7YrrIZUUgl_yZVGa2re4kPd-NB9xxBqxKh518cosrGhVPUgHZJ7n_CRwcLOxng5GSijmoCHLY3ez_8Y5eC_2d25If-2PExGr2R3E-vamZs14LMrf0MCHVr7E2qOdyJTKcFf5oPNnpUOnpcO_W4hfdVzAy5ckdW7CT6SJbIKKzPzjRPKFmYq0Pvj41IaSAAsJL2S11M74_9qMp00ptZtBQtEizsVQjNGjIzo4KD98QOwlUCcwPcJf22u6L5m8wy0-sG-7kdlNW5N6h3Zks_hHxMI_EAXWwIMMnOWoPDW8hhFZr2UhnxVh6V_a3S0OHcrm0fVYqNvj4Eysf7qoJM6MctIQ9ne2yxZ0-A_Sh5wxcLYpZtpuiVQF_6z4eDrZ3pi1589mzHa1dD8M1MS_OD1Qewdw6NvgpE9aXrevI4xi1-PvEei_xf26783HIImWyE2Gch3cLHZ1o6scCkMqL_GbUYlLVW_C3wN_QAt6H1Afos_TYMiGB0sLrTNlo0NAJV1j1ezUj-O3XTmYmVSz0M_SC-nI7QQAY2plyRfQg-ED1_k7_BA7tiB81PgO7gsSdq-7v6PvzP7_qAgfhAUeaWZU4wqrXU_rKL-iy24jlYK7Yb6OMPLzz2aNz3gvTidtTJNqcf2upVbGpNP0LOUk5rX1FOaxyNciFCukXXqs074I--Tvd4bY_eHjfH3sY6LUgsrlXBAQBnyYc_VyEXGZWnfbNkjcUZdjwg_d5poAFzqvbsNiZjV8YOqQe4hJXDxtK3d0QTgSlQeW3J-WkXQS1huNFHu-wL_Pt--Xc9S0HoQXlKiduTKFr7qO8S8HI67U3t0RAPd8wpyo35FgqhgrM-WSuRuOzZNwaK3jjYgrpgW0BogExW0WJFJ82tw4aZ97qKowOqzf1vMTn5AKy4LWbS0nG9DmduGX3XsqJRQhYabt0mTxqZrD57wmL0YoxINu0oUxyDMm3ozY7ZcgiYIK7KaopkS1vtXglNmClFCIgO4IH8Tu5a_9wltKL3j5HRawbu2Omunjie2AjjDSXG4pRpZDXpkPKhQ8GWqMKLBBdVSAXDx9-aTf4qvA908Jyirc7Vd90mu40f0c864nHR53mTJnah4prQQyWyVbeOCcezDNCjyvbuGaVKLto7tGiSLUp_GnkdtZ7T775GuE2yZdBEq4IM242FJeEl4OEXhnYV8-Z0SMSS0iGQLUKMiCDAZpGp6BZ8aFrz3f2SzkRnNZp7Y85g13bGqJEVJEs2I4w0XeljeNK3ogyWzSCf-Ns5u0YvMRvwM3WbvCpOwfMFLFi6R_zWOJOYV8gjqyGZxUmBy59n2doj3xR-ki45VBrLuz12DZYIEaFzTGOWN3P17ca6b9y7foKZwUD-3_eLt6MgcYa5sBaLOqtXcuNYf59-kAOTw&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSUk0rTkbjou2NS0r6ZEZBrlQukW99jaCaK2wq-rXTpVygUIY4Op1y360Tg2H3IHLE6xD-ThP9D9zWbu4JxVLDzIfSkGQ)