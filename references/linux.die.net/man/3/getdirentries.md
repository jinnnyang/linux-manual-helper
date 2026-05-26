---
title: getdirentries(3) - Linux man page
source: "https://linux.die.net/man/3/getdirentries"
---

# getdirentries(3) - Linux man page

## Name

getdirentries - get directory entries in a file system-independent format

## Synopsis

**#include <[dirent.h](https://linux.die.net/include/dirent.h)>**

**ssize_t getdirentries(int** *fd* **, char *** *buf* **, size_t** *nbytes* **, off_t *** *basep* **);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**getdirentries** (): _BSD_SOURCE || _SVID_SOURCE

## Description

Read directory entries from the directory specified by *fd* into *buf* . At most *nbytes* are read. Reading starts at offset **basep* , and **basep* is updated with the new position after reading.

## Return Value

**getdirentries** () returns the number of bytes read or zero when at the end of the directory. If an error occurs, -1 is returned, and *errno* is set appropriately.

## Errors

See the Linux library source code for details.

## Conforming To

Not in POSIX.1-2001. Present on the BSDs, and a few other systems. Use **[opendir](https://linux.die.net/man/3/opendir)** (3) and **[readdir](https://linux.die.net/man/3/readdir)** (3) instead.

## See Also

**[lseek](https://linux.die.net/man/2/lseek)** (2), **[open](https://linux.die.net/man/2/open)** (2)