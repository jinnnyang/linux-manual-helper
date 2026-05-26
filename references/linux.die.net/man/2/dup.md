---
title: "dup(2): duplicate file descriptor - Linux man page"
source: "https://linux.die.net/man/2/dup"
---

# dup(2) - Linux man page

## Name

dup, dup2, dup3 - duplicate a file descriptor

## Synopsis

```
#include <unistd.h>
int dup(int oldfd);int dup2(int oldfd, int newfd);
#define _GNU_SOURCE             /* See  feature_test_macros (7) */#include
<fcntl.h>              /* Obtain O_* constant definitions */#include <unistd.h>
int dup3(int oldfd, int newfd, int flags);
```

## Description

These system calls create a copy of the file descriptor *oldfd* .

**dup** () uses the lowest-numbered unused descriptor for the new descriptor.

**dup2** () makes *newfd* be the copy of *oldfd* , closing *newfd* first if necessary, but note the following:

*
: If *oldfd* is not a valid file descriptor, then the call fails, and *newfd* is not closed.

*
: If *oldfd* is a valid file descriptor, and *newfd* has the same value as *oldfd* , then **dup2** () does nothing, and returns *newfd* .

After a successful return from one of these system calls, the old and new file descriptors may be used interchangeably. They refer to the same open file description (see ***[open](https://linux.die.net/man/2/open)** (2)* ) and thus share file offset and file status flags; for example, if the file offset is modified by using ***[lseek](https://linux.die.net/man/2/lseek)** (2)* on one of the descriptors, the offset is also changed for the other.

The two descriptors do not share file descriptor flags (the close-on-exec flag). The close-on-exec flag ( **FD_CLOEXEC** ; see ***[fcntl](https://linux.die.net/man/2/fcntl)** (2)* ) for the duplicate descriptor is off.

**dup3** () is the same as **dup2** (), except that:

*
: The caller can force the close-on-exec flag to be set for the new file descriptor by specifying **O_CLOEXEC** in *flags* . See the description of the same flag in ***[open](https://linux.die.net/man/2/open)** (2)* for reasons why this may be useful.

*
: If *oldfd* equals *newfd* , then **dup3** () fails with the error **EINVAL** .

## Return Value

On success, these system calls return the new descriptor. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EBADF**
: *oldfd* isn't an open file descriptor, or *newfd* is out of the allowed range for file descriptors.

**EBUSY**
: (Linux only) This may be returned by **dup2** () or **dup3** () during a race condition with ***[open](https://linux.die.net/man/2/open)** (2)* and **dup** ().

**EINTR**
: The **dup2** () or **dup3** () call was interrupted by a signal; see ***[signal](https://linux.die.net/man/7/signal)** (7)* .

**EINVAL**
: ( **dup3** ()) *flags* contain an invalid value. Or, *oldfd* was equal to *newfd* .

**EMFILE**
: The process already has the maximum number of file descriptors open and tried to open a new one.

## Versions

**dup3** () was added to Linux in version 2.6.27; glibc support is available starting with version 2.9.

## Conforming to

**dup** (), **dup2** (): SVr4, 4.3BSD, POSIX.1-2001.

**dup3** () is Linux-specific.

## Notes

The error returned by **dup2** () is different from that returned by **fcntl(** ..., **F_DUPFD** , ... **)** when *newfd* is out of range. On some systems **dup2** () also sometimes returns **EINVAL** like **F_DUPFD** .

If *newfd* was open, any errors that would have been reported at ***[close](https://linux.die.net/man/2/close)** (2)* time are lost. A careful programmer will not use **dup2** () or **dup3** () without closing *newfd* first.

## See Also

***[close](https://linux.die.net/man/2/close)** (2)* , ***[fcntl](https://linux.die.net/man/2/fcntl)** (2)* , ***[open](https://linux.die.net/man/2/open)** (2)*

## Referenced By

**[epoll](https://linux.die.net/man/7/epoll)** (7), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_dup](https://linux.die.net/man/3/explain_dup)** (3), **[explain_dup_or_die](https://linux.die.net/man/3/explain_dup_or_die)** (3), **[flock](https://linux.die.net/man/2/flock)** (2), **[getdtablesize](https://linux.die.net/man/2/getdtablesize)** (2), **[getdtablesize](https://linux.die.net/man/3/getdtablesize)** (3), **[getrlimit](https://linux.die.net/man/2/getrlimit)** (2), **[io_passfd](https://linux.die.net/man/3/io_passfd)** (3), **[ksh](https://linux.die.net/man/1/ksh)** (1), **[ksh93](https://linux.die.net/man/1/ksh93)** (1), **[lam_rfposix](https://linux.die.net/man/2/lam_rfposix)** (2), **[mksh](https://linux.die.net/man/1/mksh)** (1), **[perlfunc](https://linux.die.net/man/1/perlfunc)** (1), **[perlopentut](https://linux.die.net/man/1/perlopentut)** (1), **[pipe](https://linux.die.net/man/7/pipe)** (7), **[unix](https://linux.die.net/man/7/unix)** (7), **[xs](https://linux.die.net/man/1/xs)** (1)