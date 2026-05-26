---
title: bsd_signal(3) - Linux man page
source: "https://linux.die.net/man/3/bsd_signal"
---

# bsd_signal(3) - Linux man page

## Name

bsd_signal - signal handling with BSD semantics

## Synopsis

**#define _XOPEN_SOURCE** /* See ***[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)* */  
**#include <[signal.h](https://linux.die.net/include/signal.h)>**

**typedef void (*sighandler_t)(int);**

**sighandler_t bsd_signal(int** *signum* **, sighandler_t** *handler* **);**

## Description

The **bsd_signal** () function takes the same arguments, and performs the same task, as ***[signal](https://linux.die.net/man/2/signal)** (2)* .

The difference between the two is that **bsd_signal** () is guaranteed to provide reliable signal semantics, that is: a) the disposition of the signal is not reset to the default when the handler is invoked; b) delivery of further instances of the signal is blocked while the signal handler is executing; and c) if the handler interrupts a blocking system call, then the system call is automatically restarted. A portable application cannot rely on ***[signal](https://linux.die.net/man/2/signal)** (2)* to provide these guarantees.

## Return Value

The **bsd_signal** () function returns the previous value of the signal handler, or **SIG_ERR** on error.

## Errors

As for ***[signal](https://linux.die.net/man/2/signal)** (2)* .

## Conforming to

4.2BSD, POSIX.1-2001. POSIX.1-2008 removes the specification of **bsd_signal** (), recommending the use of ***[sigaction](https://linux.die.net/man/2/sigaction)** (2)* instead.

## Notes

Use of **bsd_signal** () should be avoided; use ***[sigaction](https://linux.die.net/man/2/sigaction)** (2)* instead.

On modern Linux systems, **bsd_signal** () and ***[signal](https://linux.die.net/man/2/signal)** (2)* are equivalent. But on older systems, ***[signal](https://linux.die.net/man/2/signal)** (2)* provided unreliable signal semantics; see ***[signal](https://linux.die.net/man/2/signal)** (2)* for details.

The use of *sighandler_t* is a GNU extension; this type is only defined if the **_GNU_SOURCE** feature test macro is defined.

## See Also

***[sigaction](https://linux.die.net/man/2/sigaction)** (2)* , ***[signal](https://linux.die.net/man/2/signal)** (2)* , ***[sysv_signal](https://linux.die.net/man/3/sysv_signal)** (3)* , ***[signal](https://linux.die.net/man/7/signal)** (7)*