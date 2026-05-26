---
title: "ftruncate(2): truncate file to specified length - Linux man page"
source: "https://linux.die.net/man/2/ftruncate"
---

# ftruncate(2) - Linux man page

## Name

truncate, ftruncate - truncate a file to a specified length

## Synopsis

**#include <[unistd.h](https://linux.die.net/include/unistd.h)>  
#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**

**int truncate(const char *** *path* **, off_t** *length* **);  
int ftruncate(int** *fd* **, off_t** *length* **);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**truncate** ():
: _BSD_SOURCE || _XOPEN_SOURCE >= 500 || _XOPEN_SOURCE && _XOPEN_SOURCE_EXTENDED  
  || /* Since glibc 2.12: */ _POSIX_C_SOURCE >= 200809L

**ftruncate** ():
: _BSD_SOURCE || _XOPEN_SOURCE >= 500 || _XOPEN_SOURCE && _XOPEN_SOURCE_EXTENDED  
  || /* Since glibc 2.3.5: */ _POSIX_C_SOURCE >= 200112L

## Description

The **truncate** () and **ftruncate** () functions cause the regular file named by *path* or referenced by *fd* to be truncated to a size of precisely *length* bytes.

If the file previously was larger than this size, the extra data is lost. If the file previously was shorter, it is extended, and the extended part reads as null bytes ('\0').

The file offset is not changed.

If the size changed, then the st_ctime and st_mtime fields (respectively, time of last status change and time of last modification; see **[stat](https://linux.die.net/man/2/stat)** (2)) for the file are updated, and the set-user-ID and set-group-ID permission bits may be cleared.

With **ftruncate** (), the file must be open for writing; with **truncate** (), the file must be writable.

## Return Value

On success, zero is returned. On error, -1 is returned, and *errno* is set appropriately.

## Errors

For **truncate** ():

**EACCES**

Search permission is denied for a component of the path prefix, or the named file is not writable by the user. (See also **[path_resolution](https://linux.die.net/man/7/path_resolution)** (7).)

**EFAULT**

*Path* points outside the process's allocated address space.

**EFBIG**

The argument *length* is larger than the maximum file size. (XSI)

**EINTR**

While blocked waiting to complete, the call was interrupted by a signal handler; see **[fcntl](https://linux.die.net/man/2/fcntl)** (2) and **[signal](https://linux.die.net/man/7/signal)** (7).

**EINVAL**

The argument *length* is negative or larger than the maximum file size.

**EIO**

An I/O error occurred updating the inode.

**EISDIR**

The named file is a directory.

**ELOOP**

Too many symbolic links were encountered in translating the pathname.
**ENAMETOOLONG**
: A component of a pathname exceeded 255 characters, or an entire pathname exceeded 1023 characters.

**ENOENT**

The named file does not exist.
**ENOTDIR**
: A component of the path prefix is not a directory.

**EPERM**

The underlying file system does not support extending a file beyond its current size.

**EROFS**

The named file resides on a read-only file system.
**ETXTBSY**
: The file is a pure procedure (shared text) file that is being executed.

For **ftruncate** () the same errors apply, but instead of things that can be wrong with *path* , we now have things that can be wrong with the file descriptor, *fd* :
**EBADF**

*fd* is not a valid descriptor.
**EBADF** or **EINVAL**
: *fd* is not open for writing.

**EINVAL**

*fd* does not reference a regular file.

## Conforming To

4.4BSD, SVr4, POSIX.1-2001 (these calls first appeared in 4.2BSD).

## Notes

The details in DESCRIPTION are for XSI-compliant systems. For non-XSI-compliant systems, the POSIX standard allows two behaviors for **ftruncate** () when *length* exceeds the file length (note that **truncate** () is not specified at all in such an environment): either returning an error, or extending the file. Like most UNIX implementations, Linux follows the XSI requirement when dealing with native file systems. However, some nonnative file systems do not permit **truncate** () and **ftruncate** () to be used to extend a file beyond its current length: a notable example on Linux is VFAT.

The original Linux **truncate** () and **ftruncate** () system calls were not designed to handle large file offsets. Consequently, Linux 2.4 added **truncate64** () and **ftruncate64** () system calls that handle large files. However, these details can be ignored by applications using glibc, whose wrapper functions transparently employ the more recent system calls where they are available.

## Bugs

A header file bug in glibc 2.12 meant that the minimum value of **_POSIX_C_SOURCE** required to expose the declaration of **ftruncate** () was 200809L instead of 200112L. This has been fixed in later glibc versions.

## See Also

**[open](https://linux.die.net/man/2/open)** (2), **[stat](https://linux.die.net/man/2/stat)** (2), **[path_resolution](https://linux.die.net/man/7/path_resolution)** (7)

## Referenced By

**[aria2c](https://linux.die.net/man/1/aria2c)** (1), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_ftruncate](https://linux.die.net/man/3/explain_ftruncate)** (3), **[explain_ftruncate_or_die](https://linux.die.net/man/3/explain_ftruncate_or_die)** (3), **[fallocate](https://linux.die.net/man/2/fallocate)** (2), **[fsync](https://linux.die.net/man/2/fsync)** (2), **[lam_rfposix](https://linux.die.net/man/2/lam_rfposix)** (2), **[pidfile](https://linux.die.net/man/3/pidfile)** (3), **[shm_open](https://linux.die.net/man/3/shm_open)** (3), **[shm_overview](https://linux.die.net/man/7/shm_overview)** (7), **[truncate](https://linux.die.net/man/1/truncate)** (1), **[xfs_io](https://linux.die.net/man/8/xfs_io)** (8)