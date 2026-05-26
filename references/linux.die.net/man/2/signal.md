---
title: "signal(2): ANSI C signal handling - Linux man page"
source: "https://linux.die.net/man/2/signal"
---

# signal(2) - Linux man page

## Name

signal - ANSI C signal handling

## Synopsis

**#include <[signal.h](https://linux.die.net/include/signal.h)>**

**typedef void (*sighandler_t)(int);**

**sighandler_t signal(int** *signum* **, sighandler_t** *handler* **);**

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-Dvy4GaLjClfzReX_r6ei8q9eBWwMcaZzDRzA0FGexw-57rPAII-rivSstKA8eXKk4tWjzMbjUYctrPpsngCIy4DXNdN0cO-Wy6VqkQneiObJfco4E)[![Advertisement](https://s0.2mdn.net/simgad/1610342236209154600)](https://ad.doubleclick.net/pcs/click?xai=AKAOjssncBG458qzeErEQW7L7X11-4An3Kj1EPCgzJMPqrobAWQOseGKBSabqYcTUCKixfHr8I4by3Qx-BobV9eJ1L_wQQWKuu8UKX_vgTngujD2--doHRKmnBKUCCFEZHr0MQEnd2340OZkBUDAnThXRVM_f6Xy0UnP4wcI-UDGHTcLx670TKV29hZZliufh3Y4ESxcqCbB6qVIDms-g7mnCkoLs2iJJPCaJMT19fra-JLDAh2QdY1m_65gEzSJfQVr1TPm1D4Agr_y81BvKPKT8VHPJSOTkifaPotkHFOf5UU6ZqwS6MbvVxr3GOnt-BaiVY0t1muwW2CVdTZeTxrTtLO3vqqb-G8zX6xozfWgTdB5rkoPgbURM4e7wx6_VvLdlwxtyloSzJg7Y5AelJmGkrzBvRuF5G81TwH9Tt1FYUCq0_xbpaM667NxcjthtIdHDJQca7oN56571QWb0ZW3v4831-7h3jjSCAwoyEsNoes_XBEAFsxWfH4wr8cunHRgq4Mu4fOlnn92itHwSxKmFw0fEwjwNf4sQYWV8cC54xsC4J3bmdAl_uchOnxPmHCNtdbE-lRnafZDOTkC7rknGMOcqQYyK9SmifAMOv7nTfhZ5IPrHkREPg-Mzm2xqaJnWkbzhbK01kH44STBqBjtIuNlIIEWdB_oth06wycj-HmkLkVicAyhxuHVLIfZhTDUJq-yT6e0ZhPATdTIovRS5mimDPMH9TtstFdKPuX8HZIA3XxX5RUZ0H5szyigqY4lQP-eHEjCPrYYKxknwrtrRdu6Stuk21IHICsGyAhpPRN28Ek8enAljIA5VbSrkWhrGDJLXN9qtMm--BXs2NIzmVTf0-nxQmfn41qe3weaKFW8Tk5or1GciwZo_XcpYtn68dBD_oGRbE3JlUWZ0-lQhHlivhGrhIFJ5ZlMbgnmWAVHnqCG4n5j25ZXroFZte17ZEhVrPggqXp8AoUUdSuueToLwjr1bnALtlTYtd5wSMDW7EWDuKHINdW1Wp3tD1RVZbLQZmcYlT8Nm5EDy-CfcseNwUi7Z9kdkePjvuBo7RqDZhDPb1BT5TtoMxKRPcbHc1DtLtVuAxDbJlQudOBPRQ4gbQ8izicdvmlu3QY1pS-Qiw1zmDgXxJkl2yRLHrEB1ju6ei1yHUG-gjBy5ThtIYkj3G1KeyMu7QD4SpF3UyK--uf61pjkwWzcaAPjFJqUAqZ6yKrRX9_hxZS8Au0mFuFP-9N2lLUWJs5n3VEjvGOgi1xWP7DldZMOP2BNGNnfNMJrWGf1pEMJSvDKJ3LJpKavIASJNu-NtbHlGb8z25sz1jtjlVCs5cZYN_9qF64l0aKkIyE3SmwZzCwfjt8OH0AH3ExhSvoA_hTWB8FU8arQdH3ebbNAQuX0SfJKj4d287_t39zVHczvpcU2ayL4mF2MLPzOcmMDwuJyAnc3dwrF2cDe3ffS5VbcXAIM2zlg8UikEVklli-85hHurEcAG0_fUXj90rn0_fhuIcmtOeogpWoQgxPqCAMtH38c506I1-Pi0DeL63j63EVhYe3jL_lAbkT42prQhgQBHMIUdJc-ifJAxgME04hSBeOwjA16s9x43GUB51hNP1BxAvHAxn1c-RLelUlzwbR0z5G9KqY9SUZzkAK2OGQgGEvj4seNA0HuXIFM0DEbwc5q&sai=AMfl-YRz-_POkNHp59KDfp3pV0_OZzQ5ooNWFZ2a8tSwTXy35zNLQdjRKVD5QboxZSHVooTHaI3BJcJA3WfybrfRfhTnOPuAxpYvCVD8J7yRzZ0LLI5vHUY54sj15mQmMxyx77QQBLbw6sFx4t57OAvZD9U_jSyranYsXBoH8_RiGoEZslnd78pjTJJ1nItBzd4jkqhWaChkUFc9VyDMPejaPKEpJT8mBuwz6QeZvANTwNeOX8nJ5QRh8h418gf_6aWmorBpyL8F3OIsyRYBQPXOMS_LmfMVSpypjNqWvCDxnlJdEBBqsGJGWsr7zB5XUuyt7S0xpJzdawV7482NfUS_V86Ya9sovVHQsQD3oh3sl9SM6dOzinhncsv3-Bl6Iwvy9D2uXZzvi3nPrnjmCcd9yxezSY0Hz9afGC46S3VDemDkjG5CyGejP3xi0SliBlf30eB9BM8gNADCcHaoXDIX7CHRQvRQY11EdqMB1tu3O3FsaEwj70NUHAJRusoqoBu6zW0MyvZuDl7pUEnYn6zuH3S2iphlsZ6pxyVKX6tCQarb7gvhAlZ5s95WCWWZeAhuf0igWDTGQIQYHaoi1kX-BdJ8iCGZ_nffJg24HpU9is8frIyuE_hWvMgLlMdzmTLwvXrNeCJVz5MJKQwoK-iS0PcnEvaNYLhtZSiqWhWHiQWbEaI4EGtZiQi13XB31RbrwRpEq2HboXrema0xNXO9ZikBERdaAi6ceX__uEr51K3qc-wA_jiPR79CVXtJ&sig=Cg0ArKJSzFCS_Gk0QTXG&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9zaXRuc2xlZXAuY29t&urlfix=1&adurl=https://www.sitnsleep.com/search%3Fq%3Dbeautyrest%2520black%26rows%3D1200%26start%3D0%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23822624595)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUtUGGLH4oDTAMzs3bYB7rtQ6QW-vpauDQQM-ivZxjKUVSEDPMNvZwFDzZOGlH8xOHWeoTys9ZKA6WNBH9WnmEHLu9TfGBiJm2i7T-1QsOauVUdPrXwp2yMMDaj6B97i6kFwjK2UL-rSP5pPUkN3GVpw6FQdbKR0vaqT3yuFg2JbBdI0tTpiuT6OPeF0fV3b-ibgUP_uNYJllm3si2fyJEqXhFGFk2RzDcP4_8d026mKNzYDfsbnctWZYrKto0JhSbZpPdagp6SMCK2FF39wpjqRlRehY71gFAjy8WYz9sExlF1NdFQQaMocUj8z2KD76NPlD22BNB-MPYCZa0OX3iMpmSG5A57js6-KmBmsWLrAZ3BTeVV7FymgzHX4SoheBIq7PRsBy2Bt-GKthBnhcbw30ZKffdZwDgn93l-ktuMziMBqU_ODHsXPpRvJPzZBtMaQ2QN29NePkDq4JF2eWIXsNxXyqw6Py0ikSJIuOpVUiM9E-qYKDKbPIL_lx37MUJkOi1USSoiLtUYros7L_LTvB6mdgL5J-gMQ4T9suL3tN69VJgmX-Wv2Yt5ci3BvYCSM45t-B-uT825peewYUqeAekRhtFE6bxgWbvviQKeIzSbvSsFFB304EV6lSTChXSApn84VDLt2p_9pDhiUykY40alptnjxIAkFwY4U0GYFq2q7UsF_-9xzdXyJ37Jxj0o5V4DWf0P_KuF3MT7RRvz5t9epJnKDrj5qjwzhyNuLcF3fiP7m9vIZO9XD_u7LJdeB7Hb59GvANDR6toOsQIGdg7Mf7zsDjkaK9CLzUjHTCH2sBqZn-x0EtuC3WYt2QZ7oQ9mVBp2p8-_4OdT6OshLn0Ih_G-wKV3J9Im1S4HxXM0c9oRNvGCqHZFyVD8mtsasnNAJwTh7C9OgGMPCMugzO8SpdRIqMSkELpU1tIBET4a_neUjtgIenU9mH5zGlsBIK6XGTXVfCRE0z2iNsFi3jX9WE75WB0amTpy4H0J_JRHhp-hS32Y8SjXs7HyNukXyb6j8xNjOib7o1IIv79IKFiuddrDrMokqpaStm_blZ3CX2oINWDHGAECqqCgSLum6elQY3mK4ECkfKqPpbji3nyDINb9RQiUYsCQHFcUgMlu6mpmzPBe4m1hSg8y0VTtJ5eFea_zLVUAKbLqnMaL5jidcQ5msqkYTqcx0ouPCvHdgKUsFKOltBjbNG-Fj_-fd9J8JXbl_OtVyceGkkO6NCMoayi09hSG6lEiSsLexZcnCJ1sO_HzSzSHr0t0dMmW-IY2_kfzcqfKWYFrO5aSOqV2wcymnoaWqeJw2ZgIvbxjYKIribqUD7yuBWACITEEQW6SWXID6UqvDLg9KUYu1kQqhqlq3M9nCVkt6Qbq77-08tMfw8kMQ0ERVY2lgDJT3IsIZyLPsXodqFDQncz77gMiYlRZk6WU_-DAj8KIION5EZJPJQWy0nKs-g5GSjJ668ZBn530m35YuEKkteMMHHzfAHZgiMzfBdZaPjnpIQO7_YCyVMs3zecI1n8rXWZtQwZDVk7jwGvZjHJwmjpnYYNjpM7cjCkPdPKz8zQlrLWr29Yjbwcnu-bzFsQUhPMYFOePBqp_IHaq5EbNWRuBCwYb8qlYBilhzwvZARZGifEDIqr9x0c6HELhCEg1s0hkapq5pI0rhCBM4DgUtoZbgwZuqmWc5RoKKL_RJ9EKUZxa_hOWzlYx43In6mBnPVBaj-I1U7pmPlNyppVddWZE14WKqDzhg058xiFXnuodkQifw-BDJuX43Jo4MRs3xjPwXfNDkbAGyweEGyxI3cdKQS1s9jX4xxZRPrZ12gKlevCHiG90ddp-RIpzGH-bd87uXQxZtm9eLldblpSCmb7HU7HDHy9aLMonyrqOCZ3RufQrWskv3nMGFMTJq5KozFCOmxTCzlIgi81N4OAPlA9lvgw4jjysx9IwOvt4kiTxU28DHRWXKEiHWfVVxGQtp-TogA0j0QRcwIckgdeEHVfiziaa36yo83mm5h0xl6QKAdUgkcEY8X9hpItpGlwfeXGy7B6ZlLhSNbMTgnxyoKaITtczfS4ybKg2jZdoDTGV5rW2WM8q6bmofY0RQ3GqZejKZf-L_YIsyLnizt79gkd2jwwuUl97o15TIUnKhuCgyN-GSqFo5x5gYYq1Tf2aljf8uEPIv01WQEEohB8iWSFuhXHqCJbAxrBT-LgTGRGpYMEFb-mxmV42VSnbxy4NARU6F91pg76lXW1mR_jg6OnesX8tFfmwokXa_lD5dajfJjANX67mA_gfZkQyG-kNaNTJnyzJeOmlAbyeInUHMFav)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRBPfBd_d1Fl1wddNlrKBWcaGbhhV7ajh0R9cGhngZoKVpdPjkxrkQpvNzTJ5mZ9Fkfreyh21XgoEls9cYDjMVzGm48Ag)

The behavior of **signal** () varies across UNIX versions, and has also varied historically across different versions of Linux. **Avoid its use** : use **[sigaction](https://linux.die.net/man/2/sigaction)** (2) instead. See *Portability* below.

**signal** () sets the disposition of the signal *signum* to *handler* , which is either **SIG_IGN** , **SIG_DFL** , or the address of a programmer-defined function (a "signal handler").

If the signal *signum* is delivered to the process, then one of the following happens:

*

If the disposition is set to **SIG_IGN** , then the signal is ignored.

*

If the disposition is set to **SIG_DFL** , then the default action associated with the signal (see **[signal](https://linux.die.net/man/7/signal)** (7)) occurs.

*

If the disposition is set to a function, then first either the disposition is reset to **SIG_DFL** , or the signal is blocked (see *Portability* below), and then *handler* is called with argument *signum* . If invocation of the handler caused the signal to be blocked, then the signal is unblocked upon return from the handler.
The signals **SIGKILL** and **SIGSTOP** cannot be caught or ignored.

## Return Value

**signal** () returns the previous value of the signal handler, or **SIG_ERR** on error.

## Errors

**EINVAL**

*signum* is invalid.

## Conforming To

C89, C99, POSIX.1-2001.

## Notes

The effects of **signal** () in a multithreaded process are unspecified.

According to POSIX, the behavior of a process is undefined after it ignores a **SIGFPE** , **SIGILL** , or **SIGSEGV** signal that was not generated by **[kill](https://linux.die.net/man/2/kill)** (2) or **[raise](https://linux.die.net/man/3/raise)** (3). Integer division by zero has undefined result. On some architectures it will generate a **SIGFPE** signal. (Also dividing the most negative integer by -1 may generate **SIGFPE** .) Ignoring this signal might lead to an endless loop.

See **[sigaction](https://linux.die.net/man/2/sigaction)** (2) for details on what happens when **SIGCHLD** is set to **SIG_IGN** .

See **[signal](https://linux.die.net/man/7/signal)** (7) for a list of the async-signal-safe functions that can be safely called from inside a signal handler.

The use of *sighandler_t* is a GNU extension, exposed if **_GNU_SOURCE** is defined; glibc also defines (the BSD-derived) *sig_t* if **_BSD_SOURCE** is defined. Without use of such a type, the declaration of **signal** () is the somewhat harder to read:

: 
  ```
  void ( *  signal  (int   signum  , void (*  handler  )(int)) ) (int);
  ```

**Portability**

The only portable use of **signal** () is to set a signal's disposition to **SIG_DFL** or **SIG_IGN** . The semantics when using **signal** () to establish a signal handler vary across systems (and POSIX.1 explicitly permits this variation); **do not use it for this purpose.**

POSIX.1 solved the portability mess by specifying **[sigaction](https://linux.die.net/man/2/sigaction)** (2), which provides explicit control of the semantics when a signal handler is invoked; use that interface instead of **signal** ().

In the original UNIX systems, when a handler that was established using **signal** () was invoked by the delivery of a signal, the disposition of the signal would be reset to **SIG_DFL** , and the system did not block delivery of further instances of the signal. This is equivalent to calling **[sigaction](https://linux.die.net/man/2/sigaction)** (2) with the following flags:

sa.sa_flags = SA_RESETHAND | SA_NODEFER;

System V also provides these semantics for **signal** (). This was bad because the signal might be delivered again before the handler had a chance to reestablish itself. Furthermore, rapid deliveries of the same signal could result in recursive invocations of the handler.

BSD improved on this situation, but unfortunately also changed the semantics of the existing **signal** () interface while doing so. On BSD, when a signal handler is invoked, the signal disposition is not reset, and further instances of the signal are blocked from being delivered while the handler is executing. Furthermore, certain blocking system calls are automatically restarted if interrupted by a signal handler (see **[signal](https://linux.die.net/man/7/signal)** (7)). The BSD semantics are equivalent to calling **[sigaction](https://linux.die.net/man/2/sigaction)** (2) with the following flags:

sa.sa_flags = SA_RESTART;

The situation on Linux is as follows:
*

The kernel's **signal** () system call provides System V semantics.

*

By default, in glibc 2 and later, the **signal** () wrapper function does not invoke the kernel system call. Instead, it calls **[sigaction](https://linux.die.net/man/2/sigaction)** (2) using flags that supply BSD semantics. This default behavior is provided as long as the **_BSD_SOURCE** feature test macro is defined. By default, **_BSD_SOURCE** is defined; it is also implicitly defined if one defines **_GNU_SOURCE** , and can of course be explicitly defined.
On glibc 2 and later, if the **_BSD_SOURCE** feature test macro is not defined, then **signal** () provides System V semantics. (The default implicit definition of **_BSD_SOURCE** is not provided if one invokes **[gcc](https://linux.die.net/man/1/gcc)** (1) in one of its standard modes ( *-std=xxx* or *-ansi* ) or defines various other feature test macros such as **_POSIX_SOURCE** , **_XOPEN_SOURCE** , or **_SVID_SOURCE** ; see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7).)
*

The **signal** () function in Linux libc4 and libc5 provide System V semantics. If one on a libc5 system includes *<bsd/signal.h>* instead of *<[signal.h](https://linux.die.net/include/signal.h)>* , then **signal** () provides BSD semantics.

## See Also

**[kill](https://linux.die.net/man/1/kill)** (1), **[alarm](https://linux.die.net/man/2/alarm)** (2), **[kill](https://linux.die.net/man/2/kill)** (2), **[killpg](https://linux.die.net/man/2/killpg)** (2), **[pause](https://linux.die.net/man/2/pause)** (2), **[sigaction](https://linux.die.net/man/2/sigaction)** (2), **[signalfd](https://linux.die.net/man/2/signalfd)** (2), **[sigpending](https://linux.die.net/man/2/sigpending)** (2), **[sigprocmask](https://linux.die.net/man/2/sigprocmask)** (2), **[sigsuspend](https://linux.die.net/man/2/sigsuspend)** (2), **[bsd_signal](https://linux.die.net/man/3/bsd_signal)** (3), **[raise](https://linux.die.net/man/3/raise)** (3), **[siginterrupt](https://linux.die.net/man/3/siginterrupt)** (3), **[sigqueue](https://linux.die.net/man/3/sigqueue)** (3), **[sigsetops](https://linux.die.net/man/3/sigsetops)** (3), **[sigvec](https://linux.die.net/man/3/sigvec)** (3), **[sysv_signal](https://linux.die.net/man/3/sysv_signal)** (3), **[signal](https://linux.die.net/man/7/signal)** (7)

## Referenced By

**[cdecl](https://linux.die.net/man/1/cdecl)** (1), **[fifo](https://linux.die.net/man/4/fifo)** (4), **[fifo](https://linux.die.net/man/7/fifo)** (7), **[getitimer](https://linux.die.net/man/2/getitimer)** (2), **[inndcomm](https://linux.die.net/man/3/inndcomm)** (3), **[killpg](https://linux.die.net/man/3/killpg)** (3), **[nnrpd](https://linux.die.net/man/8/nnrpd)** (8), **[prctl](https://linux.die.net/man/2/prctl)** (2), **[profil](https://linux.die.net/man/3/profil)** (3), **[sigqueue](https://linux.die.net/man/2/sigqueue)** (2), **[sigreturn](https://linux.die.net/man/2/sigreturn)** (2), **[sigset](https://linux.die.net/man/3/sigset)** (3), **[sigtimedwait](https://linux.die.net/man/2/sigtimedwait)** (2), **[sigvec](https://linux.die.net/man/2/sigvec)** (2), **[sleep](https://linux.die.net/man/3/sleep)** (3), **[ssignal](https://linux.die.net/man/3/ssignal)** (3), **[system](https://linux.die.net/man/3/system)** (3), **[vga_blitwait](https://linux.die.net/man/3/vga_blitwait)** (3), **[wait](https://linux.die.net/man/2/wait)** (2), **[wait4](https://linux.die.net/man/2/wait4)** (2) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXANyH99zPPboQmVu7iY8mndxglmSgrSEcTFp2yMJ5hYITyOcu7UHTUDu_naI8EZOULVdOmaNCyNDwVy-bB54tfMDOcbcy4TFMO_TsPXhBHyI9_nzKQmun3tpOlMEC4Yp8VyU3IzwIIrGoN5vohxz5bbV19dRD1UKe-crecAACfqydoztsAO5cfBRlavh1rYId_Nn2CrK_snmZ-eOKSbXH5SFONAjSm1JLlB1Tx3H2ezgWrGTLqdXPIRhSJh47fey7sGR_Eg4daJ-cuFXF99S_4r0Qn9MrzP4BAsj6fFMx6ZF48pwnPktybXaFlF9AgN_tzTzSKNBFC5ePcab0w8C4gsxrjKJyR4M3XeKTpbhm2AuAQQNZ2b6HnLMmSBxcIk15TA2pFuP4BrRCo5TdwYr9mwkKMN9fqTZu_27-CMqQ_HVnlsupW_SjVMYpjMjG7918BXqPheBRAXnyAqppctyozMM9YNmZafQTzoEEHhAM3sAVrH62cchStwb4BHlgKEEQOct4jkc4EjRXUdcQsvv2GHD6ys0OUWO6itHjMmY-8Apn7I5gzi2noQJBgAK4-sllJbCux6dBnbalk_GMXIkF3q7miVRlrqwgZltQ5BMqoSfEJT1JPf65Bi736qTWYYMZhZ3cmLz043URXkN5m2PJzBtKOqvPbUlIKumfX2bDnBchc4tSWWBxNorA6m7XXWDYWGYZ34A-_6zmJSmbbaMczTNC6mGNAVAWWm10nUJbd1pXCwzx7AjhQhw2KnLss0VjYj3kjmIavdXgxYMxC0_JKahh8UWxjc0goL_uWnTDs-O2m8y4MTiMuSnngZMXmpefGkZCuuPr-J6DnH6nP_-n9iG4HR41AJuMHjGHRDsIAxHHU-SI-a-Zjk5px3wkxQLYOok4x_WHeqv1Zr-J6e2zWjzBJ1gIvIrLwsLejfVTKKPKGDaISu0yStb-fP1Kf2BIYSZnOBGH3BQnnGNZtRTSr9fliRUq7NArkLOLW6KgJyOMOQZb5iZvp2tyFwbqYhJ_vjmEfps8RYPSL_YNI6YqvQlE0g8ZdV2m7rZVH6qnLnaD1868iFvkTgHMUJs0S51uIHuOPPpkpiZypZFOd6c8ty5UqGXvEzew4C5eZjC5lUrfudKqvLC1ALI8s6X-gF31TlX9RTdaM-gSzryu-q7nHtUC0Qv4Y-MfjDTNBQ4k06L_adKFS5ZJ0h2W7NFJq2qlWm_K0BSQA6NON5Xrbybn_QH18l5-ZqBPp1KPTRsnUt254Ywc-gC9OgybnG4Tb1Ilk4TG1JtRLHafGaiKwPJe6zVs9Cqf3r34c7sNUdfMqaa_xbYta4JZDBvSyeSmyHzWmElepClbpa3Fbo9YhIgeVtJhZG1nmpUbcMm7mW7EAfdaYwTHmN2EcpsejPUAkAN7lwF2yKbhwmKEOiP0jKLxcb79cvlffyPxPitI2RplZwbMOvJw6inFtPCd60sfC0Ngv8B1titA8DU7OVc_pOkvB9OxzwKH0E9-LEKcL_vlexTOGqdeh73SLCJO9EfPwvXWroN7rrTULy24U9aFQOOo33xVkK2P4f7SKzjzdHjG1Mvh4RhO_Mz8Ry3Rfb8L-ONnW-r8AK20oJEyB5aAdeh7ND9qDSd4uUXMuSQ7hMLjIsWnE9QKV5n4x7xTKcj-XrRn-IUZn9Ghd-xyR3L0VJ3aBsvujzw97TYVNVGqEnScsSWuHTCk06NCUOutXc6HJEiL24xsi0TLhdlM0S8kkQhykLymWjyB6bzd8Z6s97BR_A9dNFWkO3EFwr2Udyz4HATieqI3IsqTJsUU1DX0KZraDXRWLrhDEim9ccXY8rr5ne6-LXGrf4moQLf4rtiJAvTvZxUVSDacmlAv1krOuDtWtlHoBXuvjqdbYa4g9vplyIFRKieXAevNTOZkBNnoC57o4CpGNPMB8anwQ-TxLJ0U21KYtbcvEWYFkYzFFMTawj2cTS3HT70iFnWJE747Lugzzer2QOdtfLC_v-OaN3xg_ulyh0gLcPD2u4YwdWEXrHbJCvVAPaOyyIa2ANsZdn6uE6L4_7ofd2ZFsggTY9O227nGHwGceFB0jkM3zBgCcnW30Q0-kvo0Pny1_xV_s_3DRae9_x4uablvaI0dAkR3VXLeFPzQpvrWeL2w1VlbW9CHgFz37SyRwD1CVnj3TXgDdjMfsVPX-fjaJXrcs3bShp6h0gI4l6uOndFWxMvDQX1qYpXL2tHbU2RvFuOhz9HdADxZRkw6PE1Th0vP4jT-m0ltbQaKqxsFSz1TZfWEXQluXD2zY5-RhaUxJ5FMChwaUgDNZcsKjhJkecVUnE3vGyQnD42GvQKsQPX6_Ib3j70e1RxNIKUpm-allNBUPr-1wzII7_fgfVyy5iorHykHymNP4LDWD1ExomiDQO8m4a_EdVgcSftOcsrTw96rrWBu2XZac_JpK5qTnyxq6w0K2hCmCZC2sGtLzVuoQ5sRX&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRcn5brj5VTGgeYvCMZbcFDcgSRxH7lQBoT0em--EcjLsM96upzSZ9rUw1pRnIs2QT3gy7L7e-36IYnkt8Kuhn4zjn0uw)