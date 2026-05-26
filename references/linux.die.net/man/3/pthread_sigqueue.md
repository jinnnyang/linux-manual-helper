---
title: pthread_sigqueue(3) - Linux man page
source: "https://linux.die.net/man/3/pthread_sigqueue"
---

# pthread_sigqueue(3) - Linux man page

## Name

pthread_sigqueue - queue a signal and data to a thread

## Synopsis

```
#include <pthread.h>

int pthread_sigqueue(pthread_t *  thread  , int   sig  ,
                     const union sigval   value  );
```

Compile and link with *-pthread* .

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**pthread_sigqueue** (): _GNU_SOURCE

## Description

The **pthread_sigqueue** () function performs a similar task to **[sigqueue](https://linux.die.net/man/3/sigqueue)** (3), but, rather than sending a signal to a process, it sends a signal to a thread in the same process as the calling thread.

The *thread* argument is the ID of a thread in the same process as the caller. The *sig* argument specifies the signal to be sent. The *value* argument specifies data to accompany the signal; see **[sigqueue](https://linux.die.net/man/3/sigqueue)** (3) for details.

## Return Value

On success, **pthread_sigqueue** () returns 0; on error, it returns an error number.

## Errors

**EAGAIN**

The limit of signals which may be queued has been reached. (See **[signal](https://linux.die.net/man/7/signal)** (7) for further information.)

**EINVAL**

*sig* was invalid.

**ENOSYS**

**pthread_sigqueue** () is not supported on this system.

**ESRCH**

*thread* is not valid.

## Versions

The **pthread_sigqueue** () function first appeared in glibc 2.11.

## Conforming To

This function is a GNU extension.

## See Also

**[rt_tgsigqueueinfo](https://linux.die.net/man/2/rt_tgsigqueueinfo)** (2), **[sigaction](https://linux.die.net/man/2/sigaction)** (2), **[pthread_sigmask](https://linux.die.net/man/3/pthread_sigmask)** (3), **[sigqueue](https://linux.die.net/man/3/sigqueue)** (3), **[sigwait](https://linux.die.net/man/3/sigwait)** (3), **[pthreads](https://linux.die.net/man/7/pthreads)** (7), **[signal](https://linux.die.net/man/7/signal)** (7)

## Referenced By

**[rt_sigqueueinfo](https://linux.die.net/man/2/rt_sigqueueinfo)** (2)