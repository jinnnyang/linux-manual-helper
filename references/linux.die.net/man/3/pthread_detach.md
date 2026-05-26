---
title: "pthread_detach(3): detach thread - Linux man page"
source: "https://linux.die.net/man/3/pthread_detach"
---

# pthread_detach(3) - Linux man page

## Name

pthread_detach - detach a thread

## Synopsis

```
#include <pthread.h>int pthread_detach(pthread_t thread);
```

Compile and link with *-pthread* .

## Description

The **pthread_detach** () function marks the thread identified by *thread* as detached. When a detached thread terminates, its resources are automatically released back to the system without the need for another thread to join with the terminated thread.

Attempting to detach an already detached thread results in unspecified behavior.

## Return Value

On success, **pthread_detach** () returns 0; on error, it returns an error number.

## Errors

**EINVAL**
: *thread* is not a joinable thread.

**ESRCH**
: No thread with the ID *thread* could be found.

## Conforming to

POSIX.1-2001.

## Notes

Once a thread has been detached, it can't be joined with ***[pthread_join](https://linux.die.net/man/3/pthread_join)** (3)* or be made joinable again.

A new thread can be created in a detached state using ***[pthread_attr_setdetachstate](https://linux.die.net/man/3/pthread_attr_setdetachstate)** (3)* to set the detached attribute of the *attr* argument of ***[pthread_create](https://linux.die.net/man/3/pthread_create)** (3)* .

The detached attribute merely determines the behavior of the system when the thread terminates; it does not prevent the thread from being terminated if the process terminates using ***[exit](https://linux.die.net/man/3/exit)** (3)* (or equivalently, if the main thread returns).

Either ***[pthread_join](https://linux.die.net/man/3/pthread_join)** (3)* or **pthread_detach** () should be called for each thread that an application creates, so that system resources for the thread can be released. (But note that the resources of all threads are freed when the process terminates.)

## Example

The following statement detaches the calling thread:

pthread_detach(pthread_self());

## See Also

***[pthread_attr_setdetachstate](https://linux.die.net/man/3/pthread_attr_setdetachstate)** (3)* , ***[pthread_cancel](https://linux.die.net/man/3/pthread_cancel)** (3)* , ***[pthread_create](https://linux.die.net/man/3/pthread_create)** (3)* , ***[pthread_exit](https://linux.die.net/man/3/pthread_exit)** (3)* , ***[pthread_join](https://linux.die.net/man/3/pthread_join)** (3)* , ***[pthreads](https://linux.die.net/man/7/pthreads)** (7)*

## Referenced By

**[cp_thread](https://linux.die.net/man/3/cp_thread)** (3), **[pthread_attr_getdetachstate](https://linux.die.net/man/3/pthread_attr_getdetachstate)** (3)