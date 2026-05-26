---
title: openat(2) - Linux man page
source: "https://linux.die.net/man/2/openat"
---

# openat(2) - Linux man page

## Name

openat - open a file relative to a directory file descriptor

## Synopsis

```
#include <fcntl.h>

int openat(int   dirfd  , const char *  pathname  , int   flags  );
int openat(int   dirfd  , const char *  pathname  , int   flags  , mode_t   mode  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**openat** ():
: Since glibc 2.10:
: _XOPEN_SOURCE >= 700 || _POSIX_C_SOURCE >= 200809L
: Before glibc 2.10:
: _ATFILE_SOURCE

## Description

The **openat** () system call operates in exactly the same way as **[open](https://linux.die.net/man/2/open)** (2), except for the differences described in this manual page.

If the pathname given in *pathname* is relative, then it is interpreted relative to the directory referred to by the file descriptor *dirfd* (rather than relative to the current working directory of the calling process, as is done by **[open](https://linux.die.net/man/2/open)** (2) for a relative pathname).

If *pathname* is relative and *dirfd* is the special value **AT_FDCWD** , then *pathname* is interpreted relative to the current working directory of the calling process (like **[open](https://linux.die.net/man/2/open)** (2)).

If *pathname* is absolute, then *dirfd* is ignored.

## Return Value

On success, **openat** () returns a new file descriptor. On error, -1 is returned and *errno* is set to indicate the error.

## Errors

The same errors that occur for **[open](https://linux.die.net/man/2/open)** (2) can also occur for **openat** (). The following additional errors can occur for **openat** ():

**EBADF**

*dirfd* is not a valid file descriptor.
**ENOTDIR**
: *pathname* is relative and *dirfd* is a file descriptor referring to a file other than a directory.

## Versions

**openat** () was added to Linux in kernel 2.6.16; library support was added to glibc in version 2.4.

## Conforming To

POSIX.1-2008. A similar system call exists on Solaris.

## Notes

**openat** () and other similar system calls suffixed "at" are supported for two reasons.

First, **openat** () allows an application to avoid race conditions that could occur when using **[open](https://linux.die.net/man/2/open)** (2) to open files in directories other than the current working directory. These race conditions result from the fact that some component of the directory prefix given to **[open](https://linux.die.net/man/2/open)** (2) could be changed in parallel with the call to **[open](https://linux.die.net/man/2/open)** (2). Such races can be avoided by opening a file descriptor for the target directory, and then specifying that file descriptor as the *dirfd* argument of **openat** ().

Second, **openat** () allows the implementation of a per-thread "current working directory", via file **descriptor** (s) maintained by the application. (This functionality can also be obtained by tricks based on the use of */proc/self/fd/* dirfd, but less efficiently.)

## See Also

**[faccessat](https://linux.die.net/man/2/faccessat)** (2), **[fchmodat](https://linux.die.net/man/2/fchmodat)** (2), **[fchownat](https://linux.die.net/man/2/fchownat)** (2), **[fstatat](https://linux.die.net/man/2/fstatat)** (2), **[futimesat](https://linux.die.net/man/2/futimesat)** (2), **[linkat](https://linux.die.net/man/2/linkat)** (2), **[mkdirat](https://linux.die.net/man/2/mkdirat)** (2), **[mknodat](https://linux.die.net/man/2/mknodat)** (2), **[open](https://linux.die.net/man/2/open)** (2), **[readlinkat](https://linux.die.net/man/2/readlinkat)** (2), **[renameat](https://linux.die.net/man/2/renameat)** (2), **[symlinkat](https://linux.die.net/man/2/symlinkat)** (2), **[unlinkat](https://linux.die.net/man/2/unlinkat)** (2), **[utimensat](https://linux.die.net/man/2/utimensat)** (2), **[mkfifoat](https://linux.die.net/man/3/mkfifoat)** (3), **[path_resolution](https://linux.die.net/man/7/path_resolution)** (7)

## Referenced By

**[scandirat](https://linux.die.net/man/3/scandirat)** (3), **[spu_create](https://linux.die.net/man/2/spu_create)** (2), **[symlink](https://linux.die.net/man/7/symlink)** (7)