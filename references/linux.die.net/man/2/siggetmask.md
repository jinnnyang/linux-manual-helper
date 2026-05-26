---
title: "siggetmask(2): change signal mask - Linux man page"
source: "https://linux.die.net/man/2/siggetmask"
---

# siggetmask(2) - Linux man page

## Name

sigblock, siggetmask, sigsetmask, sigmask - manipulate the signal mask

## Synopsis

**#include <[signal.h](https://linux.die.net/include/signal.h)>**

**int sigblock(int** *mask* **);**

**int siggetmask(void);**

**int sigsetmask(int** *mask* **);**

**int sigmask(int** *signum* **);**

## Description

This interface is made obsolete by **[sigprocmask](https://linux.die.net/man/2/sigprocmask)** (2).

The **sigblock** system call adds the signals specified in *mask* to the set of signals currently being blocked from delivery.

The **sigsetmask** system call replaces the set of blocked signals totally with a new set specified in *mask* . Signals are blocked if the corresponding bit in *mask* is a 1.

The current set of blocked signals can be obtained using **siggetmask** .

The **sigmask** macro is provided to construct the mask for a given *signum* .

## Return Value

**siggetmask** returns the current set of masked signals.

**sigsetmask** and **sigblock** return the previous set of masked signals.

## Notes

Prototypes for these functions are only available if **_BSD_SOURCE** is defined before the inclusion of any system header file.

It is not possible to block **SIGKILL** or **SIGSTOP** - this restriction is silently imposed by the system.

## Conforming To

4.4BSD. These function calls appeared in BSD 4.3 and are deprecated. Use the POSIX signal facilities for new programs.

## See Also

**[kill](https://linux.die.net/man/2/kill)** (2), **[sigprocmask](https://linux.die.net/man/2/sigprocmask)** (2), **[signal](https://linux.die.net/man/7/signal)** (7)