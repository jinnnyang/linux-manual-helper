---
title: "getdtablesize(3): descriptor table size - Linux man page"
source: "https://linux.die.net/man/3/getdtablesize"
---

# getdtablesize(3) - Linux man page

## Name

getdtablesize - get descriptor table size

## Synopsis

**#include <[unistd.h](https://linux.die.net/include/unistd.h)>**

**int getdtablesize(void);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**getdtablesize** ():
: Since glibc 2.12:
: 
  ```
  _BSD_SOURCE ||
      !(_POSIX_C_SOURCE >= 200112L || _XOPEN_SOURCE >= 600)
  ```
  
  Before glibc 2.12:  
  _BSD_SOURCE || _XOPEN_SOURCE >= 500 || _XOPEN_SOURCE && _XOPEN_SOURCE_EXTENDED

## Description

**getdtablesize** () returns the maximum number of files a process can have open, one more than the largest possible value for a file descriptor.

## Return Value

The current limit on the number of open files per process.

## Errors

On Linux, **getdtablesize** () can return any of the errors described for **[getrlimit](https://linux.die.net/man/2/getrlimit)** (2); see NOTES below.

## Conforming To

SVr4, 4.4BSD (the **getdtablesize** () function first appeared in 4.2BSD). It is not specified in POSIX.1-2001; portable applications should employ *sysconf(_SC_OPEN_MAX)* instead of this call.

## Notes

**getdtablesize** () is implemented as a libc library function. The glibc version calls **[getrlimit](https://linux.die.net/man/2/getrlimit)** (2) and returns the current **RLIMIT_NOFILE** limit, or **OPEN_MAX** when that fails. The libc4 and libc5 versions return **OPEN_MAX** (set to 256 since Linux 0.98.4).

## See Also

**[close](https://linux.die.net/man/2/close)** (2), **[dup](https://linux.die.net/man/2/dup)** (2), **[getrlimit](https://linux.die.net/man/2/getrlimit)** (2), **[open](https://linux.die.net/man/2/open)** (2)