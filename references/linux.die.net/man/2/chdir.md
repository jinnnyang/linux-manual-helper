---
title: "chdir(2): change working directory - Linux man page"
source: "https://linux.die.net/man/2/chdir"
---

# chdir(2) - Linux man page

## Name

chdir, fchdir - change working directory

## Synopsis

**#include <[unistd.h](https://linux.die.net/include/unistd.h)>**

**int chdir(const char *** *path* **);  
int fchdir(int** *fd* **);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**fchdir** ():
: _BSD_SOURCE || _XOPEN_SOURCE >= 500 || _XOPEN_SOURCE && _XOPEN_SOURCE_EXTENDED  
  || /* Since glibc 2.12: */ _POSIX_C_SOURCE >= 200809L

## Description

**chdir** () changes the current working directory of the calling process to the directory specified in *path* .

**fchdir** () is identical to **chdir** (); the only difference is that the directory is given as an open file descriptor.

## Return Value

On success, zero is returned. On error, -1 is returned, and *errno* is set appropriately.

## Errors

Depending on the file system, other errors can be returned. The more general errors for **chdir** () are listed below:

**EACCES**

Search permission is denied for one of the components of *path* . (See also **[path_resolution](https://linux.die.net/man/7/path_resolution)** (7).)

**EFAULT**

*path* points outside your accessible address space.

**EIO**

An I/O error occurred.

**ELOOP**

Too many symbolic links were encountered in resolving *path* .
**ENAMETOOLONG**
: *path* is too long.

**ENOENT**

The file does not exist.

**ENOMEM**

Insufficient kernel memory was available.
**ENOTDIR**
: A component of *path* is not a directory.

The general errors for **fchdir** () are listed below:
**EACCES**

Search permission was denied on the directory open on *fd* .

**EBADF**

*fd* is not a valid file descriptor.

## Conforming To

SVr4, 4.4BSD, POSIX.1-2001.

## Notes

The current working directory is the starting point for interpreting relative pathnames (those not starting with '/').

A child process created via **[fork](https://linux.die.net/man/2/fork)** (2) inherits its parent's current working directory. The current working directory is left unchanged by **[execve](https://linux.die.net/man/2/execve)** (2).

## See Also

**[chroot](https://linux.die.net/man/2/chroot)** (2), **[getcwd](https://linux.die.net/man/3/getcwd)** (3), **[path_resolution](https://linux.die.net/man/7/path_resolution)** (7)

## Referenced By

**[archive_write_disk](https://linux.die.net/man/3/archive_write_disk)** (3), **[bmake](https://linux.die.net/man/1/bmake)** (1), **[clone](https://linux.die.net/man/2/clone)** (2), **[cpuset](https://linux.die.net/man/7/cpuset)** (7), **[dkim-filter.conf](https://linux.die.net/man/5/dkim-filter.conf)** (5), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_chdir](https://linux.die.net/man/3/explain_chdir)** (3), **[explain_chdir_or_die](https://linux.die.net/man/3/explain_chdir_or_die)** (3), **[fastrm](https://linux.die.net/man/1/fastrm)** (1), **[fts](https://linux.die.net/man/3/fts)** (3), **[ftw](https://linux.die.net/man/3/ftw)** (3), **[getcwd](https://linux.die.net/man/2/getcwd)** (2), **[innfeed](https://linux.die.net/man/1/innfeed)** (1), **[lam_rfposix](https://linux.die.net/man/2/lam_rfposix)** (2), **[mc](https://linux.die.net/man/1/mc)** (1), **[opendkim.conf](https://linux.die.net/man/5/opendkim.conf)** (5), **[path_resolution](https://linux.die.net/man/2/path_resolution)** (2), **[pivot_root](https://linux.die.net/man/2/pivot_root)** (2), **[pthreads](https://linux.die.net/man/7/pthreads)** (7), **[rmdir](https://linux.die.net/man/2/rmdir)** (2), **[star](https://linux.die.net/man/1/star)** (1), **[unshare](https://linux.die.net/man/2/unshare)** (2), **[webazolver](https://linux.die.net/man/1/webazolver)** (1)