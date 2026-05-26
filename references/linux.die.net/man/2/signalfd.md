---
title: signalfd(2) - Linux man page
source: "https://linux.die.net/man/2/signalfd"
---

# signalfd(2) - Linux man page

## Name

signalfd - create a file descriptor for accepting signals

## Synopsis

**#include <[sys/signalfd.h](https://linux.die.net/include/sys/signalfd.h)>**

**int signalfd(int** *fd* **, const sigset_t *** *mask* **, int** *flags* **);**

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-A0Ad9pwqUpw9Ck0BYNcNVkxvnuy4PTmlAZaYUGP-NWcm5J-uADvZlGzN5Lvi8PCwwxd66Lp0B6pupsPo-RM0idHIa62houLZZk_5b4_pvMEf1sF2w)[![Advertisement](https://s0.2mdn.net/simgad/1610342236209154600)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsvxMcqS6wnDiv2Rl5NuRAs1D2lz-V1CjZvtFMtAs1WcSh6uc6AfkTC0gGF6tsndY3h5nnA1PFuvnoxvkJJ-Nt-8sPtGtSuMX83jxQmHVcqmWpoF27OiKdJ0rOJhqPDzSovrwkKhgnVon7_3BkEnTEhuVquBc4ftIf73-injvdvhOwP48X6KthNEP_GZMR2gMv5Cr8JonPqU-tSyJxS4Uh3z1jmt-XtKHFHpimZ89qrH8Y35NwDfI-sGw20yegohPimR4KFY7U4sWe-C_LB2s1N4DEivMHkCfRxmQWdNOtMvLBL21nqTDqdbvvbPlMPArvYpbCfMhkeHqLPOgk1x1FmtLedxhxV4TWOIE68Xn3-KK8FSNCeApLzJnGI1IqTso0PEiaPZF6uAR1SlZt-MIBJSqgLHUgDfx43gTvogKc9RmflDWzj-TR83vNT8w4lnBRtnHSMxxZK8TyPRUKgwE-wgU10lqY53ynRtpTKR_UB26TXIYpy5sgccQi3Rafc6cYB6CfShjJv8xatT8W60P5oQRCm5rq2VJSBa2bxxTkC24fjWE45iwA3UbvzQSCoAplufV13aMaSxgGtBrHJEaqv4Q_bkGUuN0B_m4u6uw115dN95SKbybtfBtyaKo-Y6TiwNAohGJVLiGH5IkbkmRGviLo1FAN2_wfYI9XVlVydYZcayuCauHgRbSWeYA0GO3NKthKmbhadfV1XaIRhD3wjnoIUhdohNK09MiRDUHmGaq3xC5JotIh_fmNtFnEvpuOelDYcxF0zDMqInGNYYpkivXMEE_SMFRBUs4kQFXyUgbemab1HgZWZ_w1x9Mz4r9MJHIKg5qyyGAfXdZozCLjldgfUcU87QoFBu6V7MmKblNt8T4E9J5xht8H7D_8OzOOStlLMZbP8ZJ5WUA_NVfdYmYX_Q0HMKTZSmSDFYQut2PT548fpT8rHA40SwcunyAo2DPVWoG_n4_CMaROk5Ch12aAlLLGVpnBw5CuK1QFq-QdqjWWMZ44Ea_NkfNKjQCFgtfata4kImNWrKNrddDdSPNKqmWHRRl3eTEKd1qV4swD2PaY7vpjmyEanNKF21qpSHGeAYvJb31qHuGYFnlT8hHQUDJhapGQ14CPMoA5CVNIEVGe9jWw0pf8CQqt0FpY27V4J1ajHpXqImoZDxIt8J8si7Uvf2rzGkRnerwbEysxK9Xbj2gyaX9PYuTsiF5Mu2YgZktgxAAuCNMfEoaddjBizrSbcYz4VBWzEv59FN-JuzNrPQLXW9IrwybxZQgQNgdp-Uc-BaZJkcnAmhvX3zpWN_oGJVoPIDpXn_zr2HulfCrpg1sETFVfb1WNc332e6vsnScmgcuFSJ2bvla1El1O7cPepnC-iG7bQt4oY3dyu1nw14UrhdSsn-JvYpGmtcidKHekP24EpaVLF62ZyTBBnA2_Vn0oo-T0SW6yAKPi3WUAvTR5m6AcLTmxVsSTwycTEhSuH8Al5iziRXlJb5hgviWGbAAVaFHA9VS0aU0MIqBHvfrAi_h_7kD4bD2me5nqNbvgJApq9fHo-gtoWSUo64LMZulB8CCgAxiAoKry2hkQ7TAqgEUOdrsVPcF09_7ONmVt7iqgzJF_5yrysV4Tz5&sai=AMfl-YST9HTfuA_N2_xAdRE06RUrce4X6hHyf4ydUgDPCt8htj1G4Yg9TAfhwXV2q4AgG_gdZJ50n_X3p-yCRnbbDjQ2PsFZAU70AwT6sOQzfnWRifLXrKI3uXH04cZ-AdkbZewkVS4CL_ROpgT82K6eJX5qfgYfM2HgHSJ7mtH1LBmLfB-7VF97ZrbzHOPZ6BFH6pu4GsMPQd_cJUDAz-q6I5OtdXibtZtNHrOmuR8ytxDQ8V_dzHiA4mdY6p4XaEG5pG1-T_gMme727WtuJUj3kI-MAUhBaoz8vWbWx4sDN1ZvICsDGTRVHuGMsGbtw4UGC66l9jW3paY2Yb1RRWFmP_xVGiZkrlwepUVpvwyO2NTGNjpufqKusakmTwGujvgYQw-WtSzlpp3SXMHHhHvyz3ePK2YId5jlSAYpplfInpJc2sxJ_vZTzLerJyqBVMvnn0dx_N8-p-43q5n01Y6tCFpZmQftVNA_Uaem8IuPvHEKj5Sko2IuDrXbIyBJ2j1UFHFNqvP961G-_OLb-xUp6FBOfQytiIUR4EE3YQzFionN1s5jJcvLVTzvl1dLBezzSC0Ey2ZwCBUst9sViWAai4am6aFUvV3ne65utNQHbZxUN4Eg-uxmr9cLG9NHj41QoRuhRtCzcWCu3g5-xZNshljlKZQaH1TVKVc0143EtSlBDLOB5p1tPeMPs2jZ3CA-VO2qyM74oEzIl7vPuZn9TCm5pBZGQsTGr_HnIhZVsrMFmH0otATXlKNph-8eJxcrtMrB0zAOKBNWjxxXPzeqxyA0gSsu2tNN5TCav2xrkeeyvqRFDio66MbpJ6EUWxytG_NbbxBRp_aS6i-SiOVxCW71IHFbxGImUGo_fwFN&sig=Cg0ArKJSzKmIX4b_eKQN&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9zaXRuc2xlZXAuY29t&urlfix=1&adurl=https://www.sitnsleep.com/search%3Fq%3Dbeautyrest%2520black%26rows%3D1200%26start%3D0%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23822624595)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWtw0GyCkuBcDrkQfxZeHxrnPwUx8sv4DwP0lASih_oedulffhOL-2IbojZ9w8ekIQdCnWf9OmZDFR30h-Xhxj3XJsM0DFmidxMtXR4SkvnA5gl6tv4kLEJApbB7qM3BRA7v9SKssOWCUEeYdKlT4vQUVCe6Jbv_Ekfirc6PEg37xh5HXSJiok-equYPJdcQrv3zb-Oq_Y1M6D7sfOVIz_TJpwrpfexok8b21G4Ch2PrUXi8gLBoj3EpGrmsXG8qT-mqUTWZIpGBLHyoEvmSksQuGB6E7T6ZHdBZvLUfpIZ4k2FeS-CQvwIFLGAXfcwKbKRcrk_HDss-JthsfmXWDqLMFonqIhAPaxmMnptqgH4tiEYrudfC9mYODf0RQ-D-7KvwHfw8H490uq2id58cINrier6e5XYaSeKoEm9Q-arLtMHQHG4bnaIG3H4D3BY0EhcL8rZbkgPA-QPQO2WVHKG_XOBEh3w8zgg_y-gN7SioTDuepYZZ7YCrNSIfUdtDZAr4JUoJGuVv85RlP3s__zE0Wt1b89ERCAcXdk5J8KYNnGHV5_sE5LILZG890JAG_i2b6txDaIn699QoMdmlW5VU9BIOVqWoz4NtYC89-GufE7aMpBUzdMdizPqHD8GuLwEpT9qSoXf93sfRaVazlMsXFiDnCyJ6LH20vHlajRZ0Fu_lMMoH1VWDYpVhYkbSOOuoODPs0IiNVzO7fMLmIju7LA7KqgweJ59e0g36vsTNj9u-gM8qteYOww7cozHlQnMECyUlVXYl6NSBlIdqFf9RB6sN6dUJ39l-T8Wp8cy6HvChrA5lHMZYLlnQyVA9rWE45DwqNioAOKwGUW3TDg1gTRoArK3Hf7JOZzN8J_Rlx0kEttL495HmCeEqNQoL6n-4uF1XFcTUj_sBobsu7-JILAnFQzoDZuZ3YPdQdMmHEtDEGLpNPObMM8Dlt1x8BBrQET-8H5vpJKOj768l1nBzdddWZPC7Cel7hUePyH7PVzDqtieo0Oh4FLOoFEYEzt68fSWn-i_AJkG5FPwFUXE5Jb46V4--VFAyG-4SeQe4jVOlu_Hq4EeX245COH3c5rJo7VzkDReBAMLiM9RLF0JpwBW2H9TkyfdVZhRlAhLGrE1XzxYv57Rr2df-7qoV6wjJLRc7uZWClNvgClckHKyieRZiFgABv5uJF1OBTyLAasWhSvmpizPN_e5ZZ26D1NJExzCYZ2xoHVH5Vbn8L0NJaZgfi-JZz_D42nG3xUzzPuDZbveHkFY9td78JgeReui2v6QqU3reK3O5pXpPAI633NRvGAVfRmr0r7rxpH5d0p5wzF6gzRD98V6EFKeDWcZimYCh96G1g9xnkU-hH1nP5wrkyCWmbV7Jo2heELHCUvsZEjltRjS-rbcPkdp-9bDv5lzRPQyudHIdpCeMFNMatveQRKs7Nk1Xwivq-DIjkENT6Bf9hu15JE9yf4XKds610qWYV8VpFGYpe62NaBK566gwDQnJqE-y6JHcT7B5eGc6lmhE0MF4o2TAwQhVWu2CsxwH3vJhlobwe2JF9aD7HeKOz3IcSakvDjZ15FdkJD1d2mJg1Md9PcFCOYJR_Hn4vsPffA-Vncodp58hEhBt0WwfUVQFD-Y6eNU6RoTxXN1mqxn_cOnPSuDdT91Svn7PKdTyjyptBhlydMSntJEMu5xKqLBzn1T4oo5n-6EPLgr_gN6t5sAqjgzUyBOst41X1U_PzkWwcblG9vEYCpVkJNgIGKbayZx3wtqGPSh1b-6573pT0D4ZFHMAA1oue_9kc_JPPLqAog4GrB8twPxX9fmfkg6hlVvmywOzvfxpPpPvzG1fx6rtLwHaVKf-iupDIB6lraQFkA-Bkcd7uFwZ6cuR9Nz9QWd7cwbXUKGe3Cp0vAO_55WZWUh7TShof1zibyZSEkjlP4HeSskf6FM05rj5wi3uBcbSqEecwZHBOGeZt0XD5jLny0mcEe4Y3hNLMsYxd1jDTVGk16JCZGHu1ZXKvW23VNEZaMjln0GLzrzfOdg1omNQsaw_u9_7NppDpdpGG-8t0kSnq9qvXKlvxg2J8uGLPv61j4kuOJmV4q0B5IctcVtTQo5ZiNBY6hNnXBbjnv0aKGUpb6zo6JpuQ2aHez8x5vQsy0XZz_wUIbaSn1a2yn-qCSaRTOY4-EWBRoxRjYFXJj-hmBs4eCQC1WyPopHI15fZZWQNnlUQUdtOVwEnbXMN6lNbt2AXz51JhkJ1ELM396A3p3Ni7XIWLz-d-T6fk9HwxP5dWp6D-bvfhpsh_6ySMcvPs8yRCmHe0DdTj09d0zlK4tQFK6Bu9LiqXHTvw)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSnE4wcpaLKECK-U8s9j97LWM8JRCLkGdh9gbaPdQjCu8X2op0Xh_DnqXhqsCgfsMmDNCEJ2UZlWU3PcwcjW90ZJOZoJA)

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

## Referenced By

**[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_signalfd](https://linux.die.net/man/3/explain_signalfd)** (3), **[explain_signalfd_or_die](https://linux.die.net/man/3/explain_signalfd_or_die)** (3), **[signal](https://linux.die.net/man/2/signal)** (2), **[sigtimedwait](https://linux.die.net/man/2/sigtimedwait)** (2), **[timer_getoverrun](https://linux.die.net/man/2/timer_getoverrun)** (2)