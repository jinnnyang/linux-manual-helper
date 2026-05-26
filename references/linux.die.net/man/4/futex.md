---
title: "futex(4): Fast Userspace Locking - Linux man pagetemu"
source: "https://linux.die.net/man/4/futex"
---

# futex(4) - Linux man page

## Name

futex - Fast Userspace Locking

## Synopsis

```
#include <linux/futex.h>
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEBDZ_M8Bda9vTPRIjnJa5xU&pixel=true) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/da049251-07a0-4d23-b007-0b5be35f75dd.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/da049251-07a0-4d23-b007-0b5be35f75dd.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQgJqCtUeGVDGzFRS2X-9ea8BXHhe09djb4CV0j-Rqgo55q3wb-oN5Fa0CJt4hwNEdQ_fAOJfzKJwIpvSFHAqtKyY3PvQ)

The Linux kernel provides futexes ('Fast Userspace muTexes') as a building block for fast userspace locking and semaphores. Futexes are very basic and lend themselves well for building higher level locking abstractions such as POSIX mutexes.

This page does not set out to document all design decisions but restricts itself to issues relevant for application and library development. Most programmers will in fact not be using futexes directly but instead rely on system libraries built on them, such as the NPTL pthreads implementation.

A futex is identified by a piece of memory which can be shared between different processes. In these different processes, it need not have identical addresses. In its bare form, a futex has semaphore semantics; it is a counter that can be incremented and decremented atomically; processes can wait for the value to become positive.

Futex operation is entirely userspace for the non-contended case. The kernel is only involved to arbitrate the contended case. As any sane design will strive for non-contension, futexes are also optimised for this situation.

In its bare form, a futex is an aligned integer which is only touched by atomic assembler instructions. Processes can share this integer over mmap, via shared segments or because they share memory space, in which case the application is commonly called multithreaded.

## Semantics

Any futex operation starts in userspace, but it may necessary to communicate with the kernel using the ***[futex](https://linux.die.net/man/2/futex)** (2)* system call.

To 'up' a futex, execute the proper assembler instructions that will cause the host CPU to atomically increment the integer. Afterwards, check if it has in fact changed from 0 to 1, in which case there were no waiters and the operation is done. This is the non-contended case which is fast and should be common.

In the contended case, the atomic increment changed the counter from -1 (or some other negative number). If this is detected, there are waiters. Userspace should now set the counter to 1 and instruct the kernel to wake up any waiters using the FUTEX_WAKE operation.

Waiting on a futex, to 'down' it, is the reverse operation. Atomically decrement the counter and check if it changed to 0, in which case the operation is done and the futex was uncontended. In all other circumstances, the process should set the counter to -1 and request that the kernel wait for another process to up the futex. This is done using the FUTEX_WAIT operation.

The futex system call can optionally be passed a timeout specifying how long the kernel should wait for the futex to be upped. In this case, semantics are more complex and the programmer is referred to ***[futex](https://linux.die.net/man/2/futex)** (2)* for more details. The same holds for asynchronous futex waiting.

## Notes

To reiterate, bare futexes are not intended as an easy to use abstraction for end-users. Implementors are expected to be assembly literate and to have read the sources of the futex userspace library referenced below.

This man page illustrates the most common use of the ***[futex](https://linux.die.net/man/2/futex)** (2)* primitives: it is by no means the only one.

## Authors

Futexes were designed and worked on by Hubertus Franke (IBM Thomas J. Watson Research Center), Matthew Kirkwood, Ingo Molnar (Red Hat) and Rusty Russell (IBM Linux Technology Center). This page written by bert hubert.

## Versions

Initial futex support was merged in Linux 2.5.7 but with different semantics from those described above. Current semantics are available from Linux 2.5.40 onwards.

## See Also

***[futex](https://linux.die.net/man/2/futex)** (2)* , 'Fuss, Futexes and Furwocks: Fast Userlevel Locking in Linux' (proceedings of the Ottawa Linux Symposium 2002), futex example library, futex-*.tar.bz2 <URL:[ftp://ftp.kernel.org:/pub/linux/kernel/people/rusty/](ftp://ftp.kernel.org/pub/linux/kernel/people/rusty/)>.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVR9xiScrJR7WsqKX_x6jipluHppgMjI-mDGiIZd9TDCKzq3KEqSyyNg9bKtgAiiLE-Kq3gvqz-QzVgK3Ekvra9Vz4b3iLnPmlLUF6x1d1_-UraY_uiXnB25_VsF-c-eGPxlbS820qYPy-kUUAQ6P9TuBEDUn2hKe_TuxIaywp1BOO5jd3SF0BmT8Xne2ZuyYSaoWpLT8eR1PulZyJGSTIdRcCUbnUCTX--x_EQjtfsI01ld_OTxtOLyL2u1JypqHVvO46iTechsmtm57ulgsNutHEkr_yIBkUN6Pd0wYyEKTwrKgRbSy3qnfXjh5vxd_R9pcDKiyVVRLvW5I62YVzSRndKWlyoKtwTQPBRJmJrcfj0biKz-lcXU6XzzoOHi_5mckBpQZqQ68X2Efx17smcVZRC08tJTcxBroGQWxyJroi8YxtrqrKKt8B2KvKJ4Sc6q8N3I-1SUGDdjRy-wENL8cdbH8dpubDVQvlGPJOQPhBdvsLtig_I8by248PIwMgwWdSTxKNAQ0hkzgKqczGGEMRFI2u2__VM69rxzgUGJowxULKRaVqNNRwHHKwT6ayUXILoiootfdaPui1L197dPub9BCMAseAx0nqo9eIHuQI4OhEMraNCXkALh_AbDmt7XQsCCVPhSqIIVGOafDDy-rDIo5t74E1bl98zTHzT6XcxCQaCkE1buwkxb9eM93q2NWXFCm4Zn0DI5pfG7BifVUUAQeSaOGErCVqq4pbatHi5vF-Kx3Gew9WSJPeaPWRlrdeK5e8JGvd_U0gTfgR_TjYtZq-qfI8eKvMHDbgPLRfoAldBNcWGJNTvvUsH7Md4LW9XIrbfPmB4VRd3tLGQgE1yWd5rWB8Aq3tFAX-XKBd5G-fetrres0N5mjuq_CDhyqNw-9D5Bvu9J15ABs-8jI4Oc0S0hIy4PEAi_Hh0C4MvrZ8mTB8tOgKjtTtIP_9JX2grnh7qVG0Y1LJv2T4wQH0wrAdNsDSm4TLIHKW3hHA9rkNZzSaf73vvgNAwrA1Bx8eLYzwHDjWZSVd4ix-O3EB39P0XOQsOdJf6paMvJbErhiSpSSk_tLGfuEGklbdOTYtkaD1Mhy08LA30EjKyOsFvFH164jlSZfFJ7-Lv2QbaLpsEbexlRvhIdVxEhRXvzh5T7yKdHzLwQ9nce5fyI4eo_7T51RkVK1-n9gJ0opO_LAoVQ6tl3dvizuYgcNh1ZBm7HgYGrqTwCWmyvT0_TzLXf5Q6wZfkA3qDS2Ppxa00S-KGaH88jGOgZsgD3ItSNtVejBWpf990k2ot66ZbXlphNckkTdoTbslfa7lUnPQdzI2RTcwvdRRsXXuNPRhtJS9zMl5uSyx-CTcZOnljR4ZGF-dahC49wiAJePG8UOSS5QxCyIq5uKntUFevTlaRDnYct-4U6YeCGnSuG6Cgeqs3JMXGPdg4W70n1Mt8jfQtYMjRI9H6qSkZ72VwP639wb-oqzaPcpdNnH4MJwXXR6cIaXzhMhdCVS2E3H1yrlCJK7YqOauhUhT4x8A4OAVo-e6EwJglmUYpLwob61ub4XY2vfEQQQVMWimZ6NlX-OrPYizoesGH_P4vypx1zDSY9wga81qsmow_LlNLYBYO0Z0AA09tNukmtNTgZ9F8EgBBaqRRUMEF3OvgKvT00EWpkdoUCXb4ZQRBytQJJoEvwRLbMmeSAZ0I2XSiiwg06ClXFNM55wA5wZs4H27X9PMUr-fbHbwPCo5m8faa0T7fR02xZtnGid6XTe0KJKY56x1t4q_PeCBa79SabK2pUqurPZ4EtTw3TjIfWgbSgjEc2Id5WuqkdDFDkHFB1XRT54jSMR24Ll01SrqQTeSeE-xpFNBGxIeQ3FbGUa9Phpb-VD2TtqgwDK2rX8j9NfXydFz-ohrALd2LCPKXs9nq5jVOnALrwCd7fHkRQOaLVAOfPB1nfZdx62ymIKHb1A-enKMJnrZLcqt-mtEK9zSXBIxoSX0x-AAajzw5Q009IHo-3zqhI3klHh-GdKJE5dZeLsQ-wR17QSL_1gQKicfvj8MmqTwxPBoAA2dWyj-BCSLz46Ycy_4CRdcQx4Cj6x5KsVrkFhzRkeBeHu6qeJPsBe6aGKjBx2nDxHawNURt7m-1pUmfvnQdtuFANSThfPRy_svpiyy05ttdyh_ktFGBKGaUkFtbgcS3q_g6qjDMPtc4w3dNrjXyVXGQb7M4KLtl7qMmnLrCMV6txI2Jhi3rogwrjvNe62jTF3FkD08oF6gnwxseHn6B9tDNm3z-nfRFEQ0Ca7aBSDu1lJha3_kIKMuz2Du0O15UYddV9eAZGC-ey2LzPYHnmEG1aReVVnqbb-ujCvj7kwdXMkB5isKM-HwffT3uqtg9oXGhabOPVDYV4efeGNhRJnx_cj_aSYmOvRUcU5yIYwwXaYYdqrhfHhMo8kYv4rzB0JdysMnRNf9nn25lD6qGOWYXUSfUZpChl0NEtK2Hyv6qwo630zaFoEq38B3A4jj_V-kmiGoYIUpEFiZB4yWAlhuH1aereDQzYdkOkh3qEgkKA5uJPtbyMPKv7COWoXilPrDt&opi=122715837)Learn moreReplayLearn more