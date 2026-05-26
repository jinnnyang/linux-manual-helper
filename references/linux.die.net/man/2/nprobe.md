---
title: nprobe(2) - Linux man page
source: "https://linux.die.net/man/2/nprobe"
---

# nprobe(2) - Linux man page

## Name

nprobe - Report if a LAM bufferd network message is ready to be received.

## C Synopsis

#include <net.h>

int nprobe (struct nmsg *header);

## Fortran Synopsis

subroutine NPROB (nevent, ntype, nlength, nflags, nready, ierror)

integer nevent, ntype, nlength, nflags, nready, ierror

## Description

If a synchronizing message exists, information about its type, length, and flags is returned.

The *nprobe()* function accepts a pointer to a network message descriptor, defined in <net.h>. See ***[nsend](https://linux.die.net/man/2/nsend)** (2)* . Only the *nh_event* and *nh_type* fields of the network message descriptor must be filled before calling *nprobe()* . The *nh_type* and *nh_length* fields are altered after a successful probe as if ***[nrecv](https://linux.die.net/man/2/nrecv)** (2)* had been called.

Since *nprobe()* can only examine buffered messages, it cannot be used when buffers are bypassed.

## C Return Value

Upon successful completion, 1 is returned if a synchronizing message is waiting to be received, and 0 is returned if no synchronizing message is waiting. If an error occurred, -1 is returned and the global variable, *errno* is set to indicate the error.

## Fortran Return Value

Upon successful completion, the *nready* argument is set to 1 if a synchronizing message is waiting to be received, and 0 if no synchronizing message is waiting.

## See Also

***[bfctl](https://linux.die.net/man/1/bfctl)** (1)* , ***[nsend](https://linux.die.net/man/2/nsend)** (2)*