---
title: pthread_kill_other_threads_np(3) - Linux man page
source: "https://linux.die.net/man/3/pthread_kill_other_threads_np"
---

# pthread_kill_other_threads_np(3) - Linux man page

## Name

pthread_kill_other_threads_np - terminate all other threads in process

## Synopsis

```
#include <pthread.h>void pthread_kill_other_threads_np(void);
```

## Description

**pthread_kill_other_threads_np** () only has an effect in the LinuxThreads threading implementation. On that implementation, calling this function causes the immediate termination of all threads in the application, except the calling thread. The cancellation state and cancellation type of the to-be-terminated threads are ignored, and the cleanup handlers are not called in those threads.

## Conforming to

This function is a nonstandard GNU extension; hence the suffix "_np" (nonportable) in the name.

## Notes

**pthread_kill_other_threads_np** () is intended to be called just before a thread calls ***[execve](https://linux.die.net/man/2/execve)** (2)* or a similar function. This function is designed to address a limitation in the obsolete LinuxThreads implementation whereby the other threads of an application are not automatically terminated (as POSIX.1-2001 requires) during ***[execve](https://linux.die.net/man/2/execve)** (2)* .

In the NPTL threading implementation, **pthread_kill_other_threads_np** () exists, but does nothing. (Nothing needs to be done, because the implementation does the right thing during an ***[execve](https://linux.die.net/man/2/execve)** (2)* .)

## See Also

***[execve](https://linux.die.net/man/2/execve)** (2)* , ***[pthread_cancel](https://linux.die.net/man/3/pthread_cancel)** (3)* , ***[pthread_setcancelstate](https://linux.die.net/man/3/pthread_setcancelstate)** (3)* , ***[pthread_setcanceltype](https://linux.die.net/man/3/pthread_setcanceltype)** (3)* , ***[pthreads](https://linux.die.net/man/7/pthreads)** (7)*