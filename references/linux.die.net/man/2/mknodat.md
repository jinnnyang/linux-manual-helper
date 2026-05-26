---
title: mknodat(2) - Linux man page
source: "https://linux.die.net/man/2/mknodat"
---

# mknodat(2) - Linux man page

## Name

mknodat - create a special or ordinary file relative to a directory file descriptor

## Synopsis

```
#include <fcntl.h> /* Definition of AT_* constants */
#include <sys/stat.h>

int mknodat(int   dirfd  , const char *  pathname  , mode_t   mode  , dev_t   dev  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**mknodat** ():
: Since glibc 2.10:
: _XOPEN_SOURCE >= 700
: Before glibc 2.10:
: _ATFILE_SOURCE

## Description

The **mknodat** () system call operates in exactly the same way as **[mknod](https://linux.die.net/man/2/mknod)** (2), except for the differences described in this manual page.

If the pathname given in *pathname* is relative, then it is interpreted relative to the directory referred to by the file descriptor *dirfd* (rather than relative to the current working directory of the calling process, as is done by **[mknod](https://linux.die.net/man/2/mknod)** (2) for a relative pathname).

If *pathname* is relative and *dirfd* is the special value **AT_FDCWD** , then *pathname* is interpreted relative to the current working directory of the calling process (like **[mknod](https://linux.die.net/man/2/mknod)** (2)).

If *pathname* is absolute, then *dirfd* is ignored.

## Return Value

On success, **mknodat** () returns 0. On error, -1 is returned and *errno* is set to indicate the error.

## Errors

The same errors that occur for **[mknod](https://linux.die.net/man/2/mknod)** (2) can also occur for **mknodat** (). The following additional errors can occur for **mknodat** ():

**EBADF**

*dirfd* is not a valid file descriptor.
**ENOTDIR**
: *pathname* is relative and *dirfd* is a file descriptor referring to a file other than a directory.

## Versions

**mknodat** () was added to Linux in kernel 2.6.16; library support was added to glibc in version 2.4.

## Conforming To

POSIX.1-2008.

## Notes

See **[openat](https://linux.die.net/man/2/openat)** (2) for an explanation of the need for **mknodat** ().

## See Also

**[mknod](https://linux.die.net/man/2/mknod)** (2), **[openat](https://linux.die.net/man/2/openat)** (2), **[path_resolution](https://linux.die.net/man/7/path_resolution)** (7)