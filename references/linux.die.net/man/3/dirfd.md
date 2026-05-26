---
title: "dirfd(3): directory stream file descriptor - Linux man page"
source: "https://linux.die.net/man/3/dirfd"
---

# dirfd(3) - Linux man page

## Name

dirfd - get directory stream file descriptor

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>  
#include <[dirent.h](https://linux.die.net/include/dirent.h)>**

**int dirfd(DIR *** *dirp* **);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**dirfd** ():
: _BSD_SOURCE || _SVID_SOURCE  
  || /* Since glibc 2.10: */
: (_POSIX_C_SOURCE >= 200809L || _XOPEN_SOURCE >= 700)

## Description

The function **dirfd** () returns the file descriptor associated with the directory stream *dirp* .

This descriptor is the one used internally by the directory stream. As a result, it is only useful for functions which do not depend on or alter the file position, such as **[fstat](https://linux.die.net/man/2/fstat)** (2) and **[fchdir](https://linux.die.net/man/2/fchdir)** (2). It will be automatically closed when **[closedir](https://linux.die.net/man/3/closedir)** (3) is called.

## Return Value

On success, a nonnegative file descriptor is returned. On error, -1 is returned.

## Errors

POSIX.1-2008 specifies two errors, neither of which is returned by the current implementation.

**EINVAL**

*dirp* does not refer to a valid directory stream.
**ENOTSUP**
: The implementation does not support the association of a file descriptor with a directory.

## Conforming To

POSIX.1-2008. This function was a BSD extension, present in 4.3BSD-Reno, not in 4.2BSD.

## Notes

The prototype for **dirfd** () is only available if **_BSD_SOURCE** or **_SVID_SOURCE** is defined.

## See Also

**[open](https://linux.die.net/man/2/open)** (2), **[closedir](https://linux.die.net/man/3/closedir)** (3), **[opendir](https://linux.die.net/man/3/opendir)** (3), **[readdir](https://linux.die.net/man/3/readdir)** (3), **[rewinddir](https://linux.die.net/man/3/rewinddir)** (3), **[scandir](https://linux.die.net/man/3/scandir)** (3), **[seekdir](https://linux.die.net/man/3/seekdir)** (3), **[telldir](https://linux.die.net/man/3/telldir)** (3)

## Referenced By

**[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_dirfd](https://linux.die.net/man/3/explain_dirfd)** (3), **[explain_dirfd_or_die](https://linux.die.net/man/3/explain_dirfd_or_die)** (3)