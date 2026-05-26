---
title: "sem_close(3): close named semaphore - Linux man page"
source: "https://linux.die.net/man/3/sem_close"
---

# sem_close(3) - Linux man page

## Name

sem_close - close a named semaphore

## Synopsis

```
#include <semaphore.h>
int sem_close(sem_t *sem);
```

Link with *-pthread* .

## Description

**sem_close** () closes the named semaphore referred to by *sem* , allowing any resources that the system has allocated to the calling process for this semaphore to be freed.

## Return Value

On success **sem_close** () returns 0; on error, -1 is returned, with *errno* set to indicate the error.

## Errors

**EINVAL**
: *sem* is not a valid semaphore.

## Conforming to

POSIX.1-2001.

## Notes

All open named semaphores are automatically closed on process termination, or upon ***[execve](https://linux.die.net/man/2/execve)** (2)* .

## See Also

***[sem_getvalue](https://linux.die.net/man/3/sem_getvalue)** (3)* , ***[sem_open](https://linux.die.net/man/3/sem_open)** (3)* , ***[sem_post](https://linux.die.net/man/3/sem_post)** (3)* , ***[sem_unlink](https://linux.die.net/man/3/sem_unlink)** (3)* , ***[sem_wait](https://linux.die.net/man/3/sem_wait)** (3)* , ***[sem_overview](https://linux.die.net/man/7/sem_overview)** (7)*