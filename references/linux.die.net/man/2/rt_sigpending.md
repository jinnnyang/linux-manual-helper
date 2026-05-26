---
title: "rt_sigpending(2): examine pending signals - Linux man page"
source: "https://linux.die.net/man/2/rt_sigpending"
---

# rt_sigpending(2) - Linux man page

## Name

sigpending - examine pending signals

## Synopsis

**#include <[signal.h](https://linux.die.net/include/signal.h)>**

**int sigpending(sigset_t *** *set* **);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**sigpending** (): _POSIX_C_SOURCE >= 1 || _XOPEN_SOURCE || _POSIX_SOURCE

## Description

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