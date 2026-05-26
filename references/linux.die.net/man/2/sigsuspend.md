---
title: "sigsuspend(2): wait for signal - Linux man page"
source: "https://linux.die.net/man/2/sigsuspend"
---

# sigsuspend(2) - Linux man page

## Name

sigsuspend - wait for a signal

## Synopsis

**#include <[signal.h](https://linux.die.net/include/signal.h)>**

**int sigsuspend(const sigset_t *** *mask* **);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**sigsuspend** (): _POSIX_C_SOURCE >= 1 || _XOPEN_SOURCE || _POSIX_SOURCE

## Description

**sigsuspend** () temporarily replaces the signal mask of the calling process with the mask given by *mask* and then suspends the process until delivery of a signal whose action is to invoke a signal handler or to terminate a process.

If the signal terminates the process, then **sigsuspend** () does not return. If the signal is caught, then **sigsuspend** () returns after the signal handler returns, and the signal mask is restored to the state before the call to **sigsuspend** ().

It is not possible to block **SIGKILL** or **SIGSTOP** ; specifying these signals in *mask* , has no effect on the process's signal mask.

## Return Value

**sigsuspend** () always returns -1, normally with the error **EINTR** .

## Errors

**EFAULT**

*mask* points to memory which is not a valid part of the process address space.

**EINTR**

The call was interrupted by a signal.

## Conforming To

POSIX.1-2001.

## Notes

Normally, **sigsuspend** () is used in conjunction with **[sigprocmask](https://linux.die.net/man/2/sigprocmask)** (2) in order to prevent delivery of a signal during the execution of a critical code section. The caller first blocks the signals with **[sigprocmask](https://linux.die.net/man/2/sigprocmask)** (2). When the critical code has completed, the caller then waits for the signals by calling **sigsuspend** () with the signal mask that was returned by **[sigprocmask](https://linux.die.net/man/2/sigprocmask)** (2) (in the *oldset* argument).

See **[sigsetops](https://linux.die.net/man/3/sigsetops)** (3) for details on manipulating signal sets.

## See Also

**[kill](https://linux.die.net/man/2/kill)** (2), **[pause](https://linux.die.net/man/2/pause)** (2), **[sigaction](https://linux.die.net/man/2/sigaction)** (2), **[signal](https://linux.die.net/man/2/signal)** (2), **[sigprocmask](https://linux.die.net/man/2/sigprocmask)** (2), **[sigwaitinfo](https://linux.die.net/man/2/sigwaitinfo)** (2), **[sigsetops](https://linux.die.net/man/3/sigsetops)** (3), **[sigwait](https://linux.die.net/man/3/sigwait)** (3), **[signal](https://linux.die.net/man/7/signal)** (7)

## Referenced By

**[pth](https://linux.die.net/man/3/pth)** (3), **[sigpause](https://linux.die.net/man/2/sigpause)** (2), **[sigpause](https://linux.die.net/man/3/sigpause)** (3), **[sigpending](https://linux.die.net/man/2/sigpending)** (2), **[sigset](https://linux.die.net/man/3/sigset)** (3)