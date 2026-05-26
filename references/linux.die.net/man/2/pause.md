---
title: "pause(2): wait for signal - Linux man page"
source: "https://linux.die.net/man/2/pause"
---

# pause(2) - Linux man page

## Name

pause - wait for signal

## Synopsis

**#include <[unistd.h](https://linux.die.net/include/unistd.h)>**

**int pause(void);**

## Description

**pause** () causes the calling process (or thread) to sleep until a signal is delivered that either terminates the process or causes the invocation of a signal-catching function.

## Return Value

**pause** () only returns when a signal was caught and the signal-catching function returned. In this case **pause** () returns -1, and *errno* is set to **EINTR** .

## Errors

**EINTR**
: a signal was caught and the signal-catching function returned.

## Conforming to

SVr4, 4.3BSD, POSIX.1-2001.

## See Also

***[kill](https://linux.die.net/man/2/kill)** (2)* , ***[select](https://linux.die.net/man/2/select)** (2)* , ***[signal](https://linux.die.net/man/2/signal)** (2)* , ***[sigsuspend](https://linux.die.net/man/2/sigsuspend)** (2)*

## Referenced By

**[alarm](https://linux.die.net/man/2/alarm)** (2), **[sigaction](https://linux.die.net/man/2/sigaction)** (2), **[signal](https://linux.die.net/man/7/signal)** (7), **[sigprocmask](https://linux.die.net/man/2/sigprocmask)** (2), **[sigset](https://linux.die.net/man/3/sigset)** (3), **[sigvec](https://linux.die.net/man/3/sigvec)** (3), **[wait](https://linux.die.net/man/2/wait)** (2)