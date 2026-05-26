---
title: "futimes(3): change file timestamps - Linux man page"
source: "https://linux.die.net/man/3/futimes"
---

# futimes(3) - Linux man page

## Name

futimes, lutimes - change file timestamps

## Synopsis

```
#include <sys/time.h>

int futimes(int   fd  , const struct timeval   tv  [2]);

int lutimes(const char *  filename  , const struct timeval   tv  [2]);
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**futimes** (), **lutimes** (): _BSD_SOURCE

## Description

**futimes** () changes the access and modification times of a file in the same way as **[utimes](https://linux.die.net/man/2/utimes)** (2), with the difference that the file whose timestamps are to be changed is specified via a file descriptor, *fd* , rather than via a pathname.

**lutimes** () changes the access and modification times of a file in the same way as **[utimes](https://linux.die.net/man/2/utimes)** (2), with the difference that if *filename* refers to a symbolic link, then the link is not dereferenced: instead, the timestamps of the symbolic link are changed.

## Return Value

On success, zero is returned. On error, -1 is returned, and *errno* is set appropriately.

## Errors

Errors are as for **[utimes](https://linux.die.net/man/2/utimes)** (2), with the following additions for **futimes** ():

**EBADF**

*fd* is not a valid file descriptor.

**ENOSYS**

The */proc* file system could not be accessed.
The following additional error may occur for **lutimes** ():
**ENOSYS**

The kernel does not support this call; Linux 2.6.22 or later is required.

## Versions

**futimes** () is available since glibc 2.3. **lutimes** () is available since glibc 2.6, and is implemented using the **[utimensat](https://linux.die.net/man/2/utimensat)** (2) system call, which is supported since kernel 2.6.22.

## Conforming To

These functions are not specified in any standard. Other than Linux, they are only available on the BSDs.

## See Also

**[utime](https://linux.die.net/man/2/utime)** (2), **[utimensat](https://linux.die.net/man/2/utimensat)** (2), **[symlink](https://linux.die.net/man/7/symlink)** (7)

## Referenced By

**[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_futimes](https://linux.die.net/man/3/explain_futimes)** (3), **[explain_futimes_or_die](https://linux.die.net/man/3/explain_futimes_or_die)** (3), **[futimesat](https://linux.die.net/man/2/futimesat)** (2)