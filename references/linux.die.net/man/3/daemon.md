---
title: "daemon(3): run in background - Linux man page"
source: "https://linux.die.net/man/3/daemon"
---

# daemon(3) - Linux man page

## Name

daemon - run in the background

## Synopsis

**#include <[unistd.h](https://linux.die.net/include/unistd.h)>**

**int daemon(int** *nochdir* **, int** *noclose* **);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**daemon** (): _BSD_SOURCE || (_XOPEN_SOURCE && _XOPEN_SOURCE < 500)

## Description

The **daemon** () function is for programs wishing to detach themselves from the controlling terminal and run in the background as system daemons.

If *nochdir* is zero, **daemon** () changes the calling process's current working directory to the root directory ("/"); otherwise, the current working directory is left unchanged.

If *noclose* is zero, **daemon** () redirects standard input, standard output and standard error to */dev/null* ; otherwise, no changes are made to these file descriptors.

## Return Value

(This function forks, and if the **[fork](https://linux.die.net/man/2/fork)** (2) succeeds, the parent calls **[_exit](https://linux.die.net/man/2/_exit)** (2), so that further errors are seen by the child only.) On success **daemon** () returns zero. If an error occurs, **daemon** () returns -1 and sets *errno* to any of the errors specified for the **[fork](https://linux.die.net/man/2/fork)** (2) and **[setsid](https://linux.die.net/man/2/setsid)** (2).

## Conforming To

Not in POSIX.1-2001. A similar function appears on the BSDs. The **daemon** () function first appeared in 4.4BSD.

## Notes

The glibc implementation can also return -1 when */dev/null* exists but is not a character device with the expected major and minor numbers. In this case *errno* need not be set.

## See Also

**[fork](https://linux.die.net/man/2/fork)** (2), **[setsid](https://linux.die.net/man/2/setsid)** (2)

## Referenced By

**[daemonize](https://linux.die.net/man/1/daemonize)** (1), **[haveged](https://linux.die.net/man/8/haveged)** (8), **[pidfile](https://linux.die.net/man/3/pidfile)** (3), **[tcpreen](https://linux.die.net/man/1/tcpreen)** (1)