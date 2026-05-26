---
title: "raise(3): send signal to caller - Linux man page"
source: "https://linux.die.net/man/3/raise"
---

# raise(3) - Linux man page

## Name

raise - send a signal to the caller

## Synopsis

```
#include <signal.h>

int raise(int   sig  );
```

## Description

The **raise** () function sends a signal to the calling process or thread. In a single-threaded program it is equivalent to

: 
  ```
  kill(getpid(), sig);
  ```

In a multithreaded program it is equivalent to
: 
  ```
  pthread_kill(pthread_self(), sig);
  ```

If the signal causes a handler to be called, **raise** () will only return after the signal handler has returned.

## Return Value

**raise** () returns 0 on success, and nonzero for failure.

## Conforming To

C89, C99, POSIX.1-2001.

## Notes

Since version 2.3.3, glibc implements **raise** () by calling **[tgkill](https://linux.die.net/man/2/tgkill)** (2), if the kernel supports that system call. Older glibc versions implemented **raise** () using **[kill](https://linux.die.net/man/2/kill)** (2).

## See Also

**[getpid](https://linux.die.net/man/2/getpid)** (2), **[kill](https://linux.die.net/man/2/kill)** (2), **[sigaction](https://linux.die.net/man/2/sigaction)** (2), **[signal](https://linux.die.net/man/2/signal)** (2), **[pthread_kill](https://linux.die.net/man/3/pthread_kill)** (3), **[signal](https://linux.die.net/man/7/signal)** (7)

## Referenced By

**[abort](https://linux.die.net/man/3/abort)** (3), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_raise](https://linux.die.net/man/3/explain_raise)** (3), **[explain_raise_or_die](https://linux.die.net/man/3/explain_raise_or_die)** (3), **[pth](https://linux.die.net/man/3/pth)** (3), **[sigprocmask](https://linux.die.net/man/2/sigprocmask)** (2), **[sigset](https://linux.die.net/man/3/sigset)** (3), **[sigvec](https://linux.die.net/man/3/sigvec)** (3), **[ssignal](https://linux.die.net/man/3/ssignal)** (3)