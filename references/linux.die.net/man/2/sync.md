---
title: "sync(2): commit buffer cache to disk - Linux man page"
source: "https://linux.die.net/man/2/sync"
---

# sync(2) - Linux man page

## Name

sync, syncfs - commit buffer cache to disk

## Synopsis

**#include <[unistd.h](https://linux.die.net/include/unistd.h)>**

**void sync(void);**

**int syncfs(int** *fd* **);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**sync** ():
: _BSD_SOURCE || _XOPEN_SOURCE >= 500 || _XOPEN_SOURCE && _XOPEN_SOURCE_EXTENDED

**syncfs** ():
: _GNU_SOURCE

## Description

**sync** () causes all buffered modifications to file metadata and data to be written to the underlying file systems.

**syncfs** () is like **sync** (), but synchronizes just the file system containing file referred to by the open file descriptor *fd* .

## Return Value

**syncfs** () returns 0 on success; on error, it returns -1 and sets *errno* to indicate the error.

## Errors

**sync** () is always successful.

**syncfs** () can fail for at least the following reason:

**EBADF**

*fd* is not a valid file descriptor.

## Versions

**syncfs** () first appeared in Linux 2.6.39; library support was added to glibc in version 2.14.

## Conforming To

**sync** (): SVr4, 4.3BSD, POSIX.1-2001.

**syncfs** () is Linux-specific.

## Notes

Since glibc 2.2.2 the Linux prototype for **sync** () is as listed above, following the various standards. In libc4, libc5, and glibc up to 2.2.1 it was "int sync(void)", and **sync** () always returned 0.

## Bugs

According to the standard specification (e.g., POSIX.1-2001), **sync** () schedules the writes, but may return before the actual writing is done. However, since version 1.3.20 Linux does actually wait. (This still does not guarantee data integrity: modern disks have large caches.)

## See Also

**[bdflush](https://linux.die.net/man/2/bdflush)** (2), **[fdatasync](https://linux.die.net/man/2/fdatasync)** (2), **[fsync](https://linux.die.net/man/2/fsync)** (2), **[sync](https://linux.die.net/man/8/sync)** (8), **update** (8)

## Referenced By

**[apmd](https://linux.die.net/man/8/apmd)** (8), **[clubufflush](https://linux.die.net/man/8/clubufflush)** (8), **[ctrlaltdel](https://linux.die.net/man/8/ctrlaltdel)** (8), **[fclose](https://linux.die.net/man/3/fclose)** (3), **[fflush](https://linux.die.net/man/3/fflush)** (3), **[guestfish](https://linux.die.net/man/1/guestfish)** (1), **[guestfs](https://linux.die.net/man/3/guestfs)** (3), **[nfs](https://linux.die.net/man/5/nfs)** (5), **[reboot](https://linux.die.net/man/2/reboot)** (2), **[sync](https://linux.die.net/man/1/sync)** (1), **[sync_file_range](https://linux.die.net/man/2/sync_file_range)** (2), **[xfs_quota](https://linux.die.net/man/8/xfs_quota)** (8), **[zshmodules](https://linux.die.net/man/1/zshmodules)** (1)