---
title: "kinit(2): Initialize LAM process - Linux man page"
source: "https://linux.die.net/man/2/kinit"
---

# kinit(2) - Linux man page

## Name

kinit - Initialize a LAM process.

## Synopsis

int kinit (int priority);

## Description

*kinit()* initializes all internal runtime LAM data structures, most notably those necessary for interfacing with the LAM daemon. The *priority* argument sets the calling process's message synchronizing priority. Every LAM process must call *kinit()* prior to any other LAM function, however this is usually done as part of a call to ***[kenter](https://linux.die.net/man/2/kenter)** (2)* .

*kinit()* calls ***[kattach](https://linux.die.net/man/2/kattach)** (2)* after initialization to register the process with the local LAM daemon.

## Errors

ENOKDESCRIPTORS
: The LAM daemon is out of process descriptors and is unable to attach additional processes.

ENOKERNEL
: The LAM daemon is not running.

## See Also

***[kexit](https://linux.die.net/man/2/kexit)** (2)* , ***[kattach](https://linux.die.net/man/2/kattach)** (2)* , ***[kenter](https://linux.die.net/man/2/kenter)** (2)*

## Referenced By

**[ksend](https://linux.die.net/man/2/ksend)** (2)