---
title: "pthread_kill(3): send signal to thread - Linux man page"
source: "https://linux.die.net/man/3/pthread_kill"
---

# pthread_kill(3) - Linux man page

## Name

pthread_kill - send a signal to a thread

## Synopsis

```
#include <signal.h>int pthread_kill(pthread_t thread, int sig);
```

Compile and link with *-pthread* .

## Description

The **pthread_kill** () function sends the signal *sig* to *thread* , a thread in the same process as the caller. The signal is asynchronously directed to *thread* .

If *sig* is 0, then no signal is sent, but error checking is still performed; this can be used to check for the existence of a thread ID.

## Return Value

On success, **pthread_kill** () returns 0; on error, it returns an error number, and no signal is sent.

## Errors

**EINVAL**
: An invalid signal was specified.

**ESRCH**
: No thread with the ID *thread* could be found.

## Conforming to

POSIX.1-2001.

## Notes

Signal dispositions are process-wide: if a signal handler is installed, the handler will be invoked in the thread *thread* , but if the disposition of the signal is "stop", "continue", or "terminate", this action will affect the whole process.

## See Also

***[kill](https://linux.die.net/man/2/kill)** (2)* , ***[sigaction](https://linux.die.net/man/2/sigaction)** (2)* , ***[sigpending](https://linux.die.net/man/2/sigpending)** (2)* , ***[pthread_self](https://linux.die.net/man/3/pthread_self)** (3)* , ***[pthread_sigmask](https://linux.die.net/man/3/pthread_sigmask)** (3)* , ***[raise](https://linux.die.net/man/3/raise)** (3)* , ***[pthreads](https://linux.die.net/man/7/pthreads)** (7)* , ***[signal](https://linux.die.net/man/7/signal)** (7)*