---
title: signalfd4(2) - Linux man page
source: "https://linux.die.net/man/2/signalfd4"
---

# signalfd4(2) - Linux man page

## Name

signalfd - create a file descriptor for accepting signals

## Synopsis

**#include <[sys/signalfd.h](https://linux.die.net/include/sys/signalfd.h)>**

**int signalfd(int** *fd* **, const sigset_t *** *mask* **, int** *flags* **);**

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-DvshKiGdfUztXaw0uF9bR4AZznVxmBY4ecPJNuehuKxfnKG_y6oHPiuiltgHG6s7q1U2RNTn8yzg74LYrF0hnHyAVCQU-nPxXPu6kjGWgqorDedRk)[![Advertisement](https://s0.2mdn.net/simgad/1610342236209154600)](https://ad.doubleclick.net/pcs/click?xai=AKAOjss6-7nsk1Tb3m4OA3TaXSGvvzhS6WGyhjtrtB2NkGJZfC4o4k6i0K4PTGQnhzYqi0nkCxpZBu8IcYv8KLDbyCct9F5kt8e7Qw-Q9TPbZsh2qtARfox--GImcdCo9XW1jysBF3a11NQBP_bG1m6ozD_48n5UIHhg_QuRoz3CAVz4LU0AL1r4ly0MKIswbGOUzEy03OI6gNxC0jKr5zdpznuOk8sjEPUHncc_XmaZ2Rzs1VI8gx8JL7TduIGAmZW1Y3Qwlkrp_X0yrN74t6IORrfzTT2OIMCN4xUp-UfIy_urztzSYQgJFszxtg2a2pfSvkgAFzkCoxC-iteUCszAreS1JG3DKzNyO4h9TAqokc0HBGN9WwlX_DbzhHdcbXhbfpQ9Z2LoXtfzlv7xmaenWn6ipAvJ23mVvAlovFPcnALWXMMYIq1EOC_0Y719fUA4AQiMCIRona7rSGbqwE6pnGWGwGyM0_sijXChKQYIzahv4GY2bgY-rroVf3QA71gnMLr3BcYBS4vLfey6SITG7P6rDL3gij1-9kF_yTQXftMkePTtvcPJ5UNYPCxZi_wuh3kYPkro2yILQl277w1kH_2_6Ig8GFXWLGNTqzGm7tjhESJHeZ-lRN2bHN2vpr8aJrelHrgLoRPgmBMg-AdyLIcYC8aTtexmFcyaNf1CLfNnjkcVRFwKMVxUlf5FkOE2vEeVuoGgbNvfijHNrffavGf-FQOxCfoVUnQ2wSrsclgup5_SfmE5cdsiDh-V4rD3MiAxJQygDXigASRtODpV5RLOH7pPnwASGa17-UYJlyTTUZ47QW9UpRSySbBfD4bNuZw3G2KPmlmW1w9KWg3Mu0x8uqJdKGc9szt1C1siTbcHqb7EqFOouRzIOC1FKq93L6wLcx4O7W-G0Qts7eHCDv-KnR0Yb4C3GwBOghjkNQc4TuSSqlKR3xnlR3grj_ahLTjqCxxRSHXDiTCGth9C9rQBJtMqMSWnZHf7AzPHSXT2QwbhVo8Kxji8QgrntPFeA8j8CaTMfPpLaTOB-hziNsJguSzcBLUasLWS1gc0qzOEpm2xNEHFLHXncj88huZhUKEmHi_SDK1sOApWqraBF5qyKqU7wd-kdW2UT8lZB3bbx-4lkKVz6hR-9KwWQq6ViuYnXYJEQk-iz4hSoQ9x48PSVPhsDqsDt6TCyRK96RY1wDuL9v_q7o18-wnGJNm6QuwOg2LzMDYiTd_Ob7UXeA536YFOf6dtjiPRLRtC5xvmY33GFK3oFk4EDXsMW1iChvCIQqYqe1PTt_VpkHpq5ERgvPMAP8fQMNSxsChei3PtQjvnVuLdJ89OgkFzjCnUycCX6j_zOwf7Fm5-ZQMYKs-uOnAx1swZv_LSH1mZf75fNSx7TbGr8qrzJuU0rzfJn8sXGXa_v1aR_Pa8OMLTVOkbmYFZiSNV5ENDopnlCXiBJPY9TZxrG2wmpeT_vfMRCOsNQj3EQl-5yHbyiwxgFdFVjE8UEDiRlV_TL2P6y5nNbpvbB7vXU8WliNVQefjs3YtIKg4pYferw1oqIYtjWpSukaubVnpT0r1n0EqY69Obv8OOuw-mGAvxHCO84g8PHlXAUXf1WNXMPXK8rcXQOawcffCL&sai=AMfl-YQFYIq5z5iRqOieTjd8mYRP5KNdQJv4UCIjVFnC9RKC8kznoNzvpV_x_6_AOBGOR-f_01pL3CoD0n4wp6O6ndq_z8ydnijdDy-Ue4_keH8ppsGbo3lOBYnW9uFtyxtHsz5iooY4dnbV0t7DOOZRbFfBchA0M5NhxmJ4q9yO_sDyw0emPIPTuTPOo8IWsXUGNiLUvaFVImecGqbo6-DgbJvJPhlR5SWCbZeZFB8P8-D2qXGnvMj2rlC8541FURhlcWl-AoQgPEJhzYztZVM_Mm5Ww4M1gVReEwymVnC62MHK0CjmLwo3EGELvhy4r1d_t7e3cG8svfja4Otby8m_pz2PKfT2_aCgbdBaJR0X4Y6G58FH-ioVLesV0ogKi_XDZ5TuBIiv9gwFY3pe8zf3KzCEn9WcAHqZealkAq2iB9vVIr9k-d9qd5LaSx0odVBTJpZI-xfB5T7ZS8Wr_-04WyUFgOI_sCngaZl5r3XVd0Fmth2BUu1-1bF38PM3j5WUKtaV0C4QNpaNedgvxS7C6fKIyg7JyarmsfrVEMwEWXdboc1S-kskR82JpzoN0PMvR_2hRuc8wWWKFhveLKa1qsQk8FIdktdZs8qw0PXHtibp5spk5eLy28GiCKcybq9eq3R-zbq416aYCelzUW5ZcO4fnXCo1rjllpj2Bvb7Ec_S3SAcOjcBXlTgHCxhwYQSK_6XdpjE12WqoxBD8mcjcyfmMwAtZkTJyvus_IJL9VdtVzAU4IcaYVXivqU4&sig=Cg0ArKJSzJrNow-5ktKw&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9zaXRuc2xlZXAuY29t&urlfix=1&adurl=https://www.sitnsleep.com/search%3Fq%3Dbeautyrest%2520black%26rows%3D1200%26start%3D0%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23822624595)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVzxc8yBMn7ovpcQ7744Ia_dp17sKsDr_tlx2CtR0Eh1Fhbnw_NPQ781J1J8OahitCru5OvZy-xz08ZQkRQP0gkfa2oaQogt6z8dXNEQ6YbztpuzuxYUXjYhn29p-ivHoRsRDv7KL7GL1pLa-njH4cvJPd0_9sQdkVLXNsFAxz8lQruuqKBm18mbMciBt6r3yZdhDcCa9sVYG3wy0DXPgkwspLD3EeERd2SATio1wF587GWP-rNeTebnbw3_g4kw46ZZsL61IS9bY3876O_fWFKM4PKgF2_MOMd4VIL1_JdOa4Qhy5rvt4PBxWiWdWoVRSUMlUo3ywaO93tC7b583Ls-VMUByuFpUqbo4B4u1r4gvZS83y-g_f0bcN4A1UTWcE2oFMiH_H_rv61PRxd-Ks7sFahSmSgIuw59SrsugQWf2-AqPXhjAWyvyIMvJfL7-NRhodnGvUwCSA5uAg7fcedeaJ59WofJYDeBnWpk0im4swgpT9vMriQpsGJpypkmqBmaQ9hlL409Sxu444wCS_mmOIe4WHDq_5sJLUL6zJ58EsTZLafbiCFwozpAukWzWp12tqrwPAwY1KukoxcaIMxSRnOg3r9qvaPkaaKITzcCQpzEkmHLHEVukCNGYQdkXFo3yhdsywsDPjwoqJNajnwK4wjzsASIXUyFmrNQoZFqBDyOLoKKD5Cs1vt1nHOMvD6QVlhZ8ApjNZyMrdhJJZdvzMlNihlDxBTcf5tDHJesyiJKSjpnaXGz_RQoqm94NUnb_MdU6kurx3ziN6_oanKXNT9iYAL6mWtCJ6v2j8MLcDpHz2wlwkYW_NPBPA1ZoBPDZTBZxnCcD6344o4B0tsMrPJ_xfRTxa3vyHenWQNBhELHvIOYqOHDaX6bpUajkepC2Z5m9QCTPzGqr4m7Apbza3lyiwiJQd_ePWahMwPP518mJqhBCuOTyhuyQXekk_SXRDZUhQPgss1R81VJYzQgTLB0zfIsOykDuBNkkeqO4ns5HGh2bxFaMnpaAwyT31h0IZqiLLhCDpzYifdRswnqPiM2miWzJ4QdFvEtvnSt1rksJca0sZG33mvuUPJq1JHbnFuSttsLsefu7WxLxJS3Su1oqs8wcNw6p4867C4Q5IaYs1QyICa6T9x4nMJoBUMvYUhtm1aA2jQkijAPnIl1Aeof4lzHThKXNkawYK_hLG3GYNfA12t_nv_zVAwnRwP2PwblMEKka_VZLa0tRHOXLm_aRwJaKYDwQguFJimWa4n3zIEsLXHwDtuQ-5wYB4RjuRA665YkEYmohnfBHF_hUVUogSThOKHSOrFtgwUX20EyjHxAPo_O3lke13duB0zr7hZ3D0PqRhLFiqOo-JViUN-qghCXuSKONwIKfUKhuOlxqr8AYVErDDe-eq7jYTXJTWHulRa4uPMQ2cuOhz0XbAKYFcHOwVybEfH4XNdMrKUWk9-Yd-ljGKv1SVWQ0DQb8Lk5CqDWcqhRZbEYkpdj9XSAzDpMpZ97ihvFw4U2fRxaBparFPUJAOEiTGgbCDYqyIHNm9QYeTqjeeQEGczHFz2kllkCIsNVs_DQiVXlMVQdpzoJZwI1TgvadAQi9m5NdNvMc6ETa4rBLWeDk3SKKhLQclfs2ZFg7HLMAxY3HdMV-ffqKnKSX45xrRNKOJ6DkfpMEYkv0fPXuZHUTLfaS25VYlhDJjpLyxP58CWzxjwE7chgLyyyDBN9dWbGCNbwq6sy8AUQ98Llo6xrNp1KekmxUx1t5pbLdlny15_twxNeCZbjAgeXRl5bACzjkAl0OCk08otg5ODqXO4gPI7GfTcVpk2hY2TG1vtYlcwxswNwqQFUB2Ic-rfpUO8utxr2SrCwneBupd3uMtnt_aLOthg1N_PY1ihRME0mnzYFURF4xmO9D6qbAoCOJc6U6pW9arXYaMh8syR-jXCuGDmK_7yHmgYSG3qDjy-Uj0C562BMwYUS1d2Kwz7sjbiXZSzXopVBpmm8Vc_O6ltpwMBWbqHJhdp88bId9GDKj5_3QEFIXCaggo9qbE3kGFdZuvgNyeGb57oZukAt3cVzFWYIvT8wqIcxCvJSGw7NQpm-yKk6wuNf-4UuieO_AgiHhKPFcvXQbz2OzS72sF_Fw7L67eQbLCGjZJx5IYQefn3oJC6izxtSqaceer36BHmZMWfkyVBbB6oy4bXEziIs8tIcw_uli44dDrlL6Mcn1RDyUgoz0DTeG3UqNceg9Wx1RkP4kQm4FuAPB0FEQEt4JnCF4b28YIuCgrp)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQqGSz4X_z51cs52aJCa7jzPqwSCmjHvGu9Da8pRMKTaTLWHt7pToq5BFJ9rCffmSGA8gPuqDDZamRPRuzXZEXwgiye_A)

**signalfd** () creates a file descriptor that can be used to accept signals targeted at the caller. This provides an alternative to the use of a signal handler or **[sigwaitinfo](https://linux.die.net/man/2/sigwaitinfo)** (2), and has the advantage that the file descriptor may be monitored by **[select](https://linux.die.net/man/2/select)** (2), **[poll](https://linux.die.net/man/2/poll)** (2), and **[epoll](https://linux.die.net/man/7/epoll)** (7).

The *mask* argument specifies the set of signals that the caller wishes to accept via the file descriptor. This argument is a signal set whose contents can be initialized using the macros described in **[sigsetops](https://linux.die.net/man/3/sigsetops)** (3). Normally, the set of signals to be received via the file descriptor should be blocked using **[sigprocmask](https://linux.die.net/man/2/sigprocmask)** (2), to prevent the signals being handled according to their default dispositions. It is not possible to receive **SIGKILL** or **SIGSTOP** signals via a signalfd file descriptor; these signals are silently ignored if specified in *mask* .

If the *fd* argument is -1, then the call creates a new file descriptor and associates the signal set specified in *mask* with that descriptor. If *fd* is not -1, then it must specify a valid existing signalfd file descriptor, and *mask* is used to replace the signal set associated with that descriptor.

Starting with Linux 2.6.27, the following values may be bitwise ORed in *flags* to change the behaviour of **signalfd** ():

**SFD_NONBLOCK**

Set the **O_NONBLOCK** file status flag on the new open file description. Using this flag saves extra calls to **[fcntl](https://linux.die.net/man/2/fcntl)** (2) to achieve the same result.

**SFD_CLOEXEC**

Set the close-on-exec ( **FD_CLOEXEC** ) flag on the new file descriptor. See the description of the **O_CLOEXEC** flag in **[open](https://linux.die.net/man/2/open)** (2) for reasons why this may be useful.
In Linux up to version 2.6.26, the *flags* argument is unused, and must be specified as zero.

**signalfd** () returns a file descriptor that supports the following operations:
**[read](https://linux.die.net/man/2/read)** (2)
: If one or more of the signals specified in *mask* is pending for the process, then the buffer supplied to **[read](https://linux.die.net/man/2/read)** (2) is used to return one or more *signalfd_siginfo* structures (see below) that describe the signals. The **[read](https://linux.die.net/man/2/read)** (2) returns information for as many signals as are pending and will fit in the supplied buffer. The buffer must be at least *sizeof(struct signalfd_siginfo)* bytes. The return value of the **[read](https://linux.die.net/man/2/read)** (2) is the total number of bytes read.
: 
  As a consequence of the **[read](https://linux.die.net/man/2/read)** (2), the signals are consumed, so that they are no longer pending for the process (i.e., will not be caught by signal handlers, and cannot be accepted using **[sigwaitinfo](https://linux.die.net/man/2/sigwaitinfo)** (2)).
  
  If none of the signals in *mask* is pending for the process, then the **[read](https://linux.die.net/man/2/read)** (2) either blocks until one of the signals in *mask* is generated for the process, or fails with the error **EAGAIN** if the file descriptor has been made nonblocking.

**[poll](https://linux.die.net/man/2/poll)** (2), **[select](https://linux.die.net/man/2/select)** (2) (and similar)
: The file descriptor is readable (the **[select](https://linux.die.net/man/2/select)** (2) *readfds* argument; the **[poll](https://linux.die.net/man/2/poll)** (2) **POLLIN** flag) if one or more of the signals in *mask* is pending for the process.
: The signalfd file descriptor also supports the other file-descriptor multiplexing APIs: **[pselect](https://linux.die.net/man/2/pselect)** (2), **[ppoll](https://linux.die.net/man/2/ppoll)** (2), and **[epoll](https://linux.die.net/man/7/epoll)** (7).

**[close](https://linux.die.net/man/2/close)** (2)
: When the file descriptor is no longer required it should be closed. When all file descriptors associated with the same signalfd object have been closed, the resources for object are freed by the kernel.

**The signalfd_siginfo structure**

The format of the *signalfd_siginfo* **structure** (s) returned by **[read](https://linux.die.net/man/2/read)** (2)s from a signalfd file descriptor is as follows:
: 
  ```
  struct signalfd_siginfo {
      uint32_t ssi_signo;   /* Signal number */
      int32_t  ssi_errno;   /* Error number (unused) */
      int32_t  ssi_code;    /* Signal code */
      uint32_t ssi_pid;     /* PID of sender */
      uint32_t ssi_uid;     /* Real UID of sender */
      int32_t  ssi_fd;      /* File descriptor (SIGIO) */
      uint32_t ssi_tid;     /* Kernel timer ID (POSIX timers)
      uint32_t ssi_band;    /* Band event (SIGIO) */
      uint32_t ssi_overrun; /* POSIX timer overrun count */
      uint32_t ssi_trapno;  /* Trap number that caused signal */
      int32_t  ssi_status;  /* Exit status or signal (SIGCHLD) */
      int32_t  ssi_int;     /* Integer sent by  sigqueue (3) */
      uint64_t ssi_ptr;     /* Pointer sent by  sigqueue (3) */
      uint64_t ssi_utime;   /* User CPU time consumed (SIGCHLD) */
      uint64_t ssi_stime;   /* System CPU time consumed (SIGCHLD) */
      uint64_t ssi_addr;    /* Address that generated signal
                               (for hardware-generated signals) */
      uint8_t  pad[ X ];      /* Pad size to 128 bytes (allow for
                                additional fields in the future) */
  };
  ```

Each of the fields in this structure is analogous to the similarly named field in the *siginfo_t* structure. The *siginfo_t* structure is described in **[sigaction](https://linux.die.net/man/2/sigaction)** (2). Not all fields in the returned *signalfd_siginfo* structure will be valid for a specific signal; the set of valid fields can be determined from the value returned in the *ssi_code* field. This field is the analog of the *siginfo_t si_code* field; see **[sigaction](https://linux.die.net/man/2/sigaction)** (2) for details.

****[fork](https://linux.die.net/man/2/fork)** (2) semantics**

After a **[fork](https://linux.die.net/man/2/fork)** (2), the child inherits a copy of the signalfd file descriptor. A **[read](https://linux.die.net/man/2/read)** (2) from the file descriptor in the child will return information about signals queued to the child.

****[execve](https://linux.die.net/man/2/execve)** (2) semantics**

Just like any other file descriptor, a signalfd file descriptor remains open across an **[execve](https://linux.die.net/man/2/execve)** (2), unless it has been marked for close-on-exec (see **[fcntl](https://linux.die.net/man/2/fcntl)** (2)). Any signals that were available for reading before the **[execve](https://linux.die.net/man/2/execve)** (2) remain available to the newly loaded program. (This is analogous to traditional signal semantics, where a blocked signal that is pending remains pending across an **[execve](https://linux.die.net/man/2/execve)** (2).)

**Thread semantics**

The semantics of signalfd file descriptors in a multithreaded program mirror the standard semantics for signals. In other words, when a thread reads from a signalfd file descriptor, it will read the signals that are directed to the thread itself and the signals that are directed to the process (i.e., the entire thread group). (A thread will not be able to read signals that are directed to other threads in the process.)

## Return Value

On success, **signalfd** () returns a signalfd file descriptor; this is either a new file descriptor (if *fd* was -1), or *fd* if *fd* was a valid signalfd file descriptor. On error, -1 is returned and *errno* is set to indicate the error.

## Errors

**EBADF**

The *fd* file descriptor is not a valid file descriptor.

**EINVAL**

*fd* is not a valid signalfd file descriptor.

**EINVAL**

*flags* is invalid; or, in Linux 2.6.26 or earlier, *flags* is nonzero.

**EMFILE**

The per-process limit of open file descriptors has been reached.

**ENFILE**

The system-wide limit on the total number of open files has been reached.

**ENODEV**

Could not mount (internal) anonymous inode device.

**ENOMEM**

There was insufficient memory to create a new signalfd file descriptor.

## Versions

**signalfd** () is available on Linux since kernel 2.6.22. Working support is provided in glibc since version 2.8. The **signalfd4** () system call (see NOTES) is available on Linux since kernel 2.6.27.

## Conforming To

**signalfd** () and **signalfd4** () are Linux-specific.

## Notes

The underlying Linux system call requires an additional argument, *size_t sizemask* , which specifies the size of the *mask* argument. The glibc **signalfd** () wrapper function does not include this argument, since it provides the required value for the underlying system call.

A process can create multiple signalfd file descriptors. This makes it possible to accept different signals on different file descriptors. (This may be useful if monitoring the file descriptors using **[select](https://linux.die.net/man/2/select)** (2), **[poll](https://linux.die.net/man/2/poll)** (2), or **[epoll](https://linux.die.net/man/7/epoll)** (7): the arrival of different signals will make different descriptors ready.) If a signal appears in the *mask* of more than one of the file descriptors, then occurrences of that signal can be read (once) from any one of the descriptors.

**Underlying Linux system calls**

There are two underlying Linux system calls: **signalfd** () and the more recent **signalfd4** (). The former system call does not implement a *flags* argument. The latter system call implements the *flags* values described above. Starting with glibc 2.9, the **signalfd** () wrapper function will use **signalfd4** () where it is available.

## Bugs

In kernels before 2.6.25, the *ssi_ptr* and *ssi_int* fields are not filled in with the data accompanying a signal sent by **[sigqueue](https://linux.die.net/man/3/sigqueue)** (3).

## Example

The program below accepts the signals **SIGINT** and **SIGQUIT** via a signalfd file descriptor. The program terminates after accepting a **SIGQUIT** signal. The following shell session demonstrates the use of the program:

: 
  ```
  $  ./signalfd_demo
  ^C                    # Control-C generates SIGINT
  Got SIGINT
   ^C
   Got SIGINT
   ^\                     # Control-\ generates SIGQUIT
  Got SIGQUIT
  $
  ```

**Program source**

```
#include <sys/signalfd.h>
#include <signal.h>
#include <unistd.h>
#include <stdlib.h>
#include <stdio.h>

#define handle_error(msg) \
    do { perror(msg); exit(EXIT_FAILURE); } while (0)

int
main(int argc, char *argv[])
{
    sigset_t mask;
    int sfd;
    struct signalfd_siginfo fdsi;
    ssize_t s;

   sigemptyset(&mask);
    sigaddset(&mask, SIGINT);
    sigaddset(&mask, SIGQUIT);

   /* Block signals so that they aren't handled
       according to their default dispositions */

   if (sigprocmask(SIG_BLOCK, &mask, NULL) == -1)
        handle_error("sigprocmask");

   sfd = signalfd(-1, &mask, 0);
    if (sfd == -1)
        handle_error("signalfd");

   for (;;) {
        s = read(sfd, &fdsi, sizeof(struct signalfd_siginfo));
        if (s != sizeof(struct signalfd_siginfo))
            handle_error("read");

       if (fdsi.ssi_signo == SIGINT) {
            printf("Got SIGINT\n");
        } else if (fdsi.ssi_signo == SIGQUIT) {
            printf("Got SIGQUIT\n");
            exit(EXIT_SUCCESS);
        } else {
            printf("Read unexpected signal\n");
        }
    }
}
```

## See Also

**[eventfd](https://linux.die.net/man/2/eventfd)** (2), **[poll](https://linux.die.net/man/2/poll)** (2), **[read](https://linux.die.net/man/2/read)** (2), **[select](https://linux.die.net/man/2/select)** (2), **[sigaction](https://linux.die.net/man/2/sigaction)** (2), **[sigprocmask](https://linux.die.net/man/2/sigprocmask)** (2), **[sigwaitinfo](https://linux.die.net/man/2/sigwaitinfo)** (2), **[timerfd_create](https://linux.die.net/man/2/timerfd_create)** (2), **[sigsetops](https://linux.die.net/man/3/sigsetops)** (3), **[sigwait](https://linux.die.net/man/3/sigwait)** (3), **[epoll](https://linux.die.net/man/7/epoll)** (7), **[signal](https://linux.die.net/man/7/signal)** (7)