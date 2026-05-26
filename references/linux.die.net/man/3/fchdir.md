---
title: "fchdir(3): change working directory - Linux man page"
source: "https://linux.die.net/man/3/fchdir"
---

# fchdir(3) - Linux man page

## Prolog

This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.

## Name

fchdir - change working directory

## Synopsis

**#include <[unistd.h](https://linux.die.net/include/unistd.h)>  
**

int fchdir(int *fildes* **);  
**

## Description

The *fchdir* () function shall be equivalent to *chdir* () except that the directory that is to be the new current working directory is specified by the file descriptor *fildes* .

A conforming application can obtain a file descriptor for a file of type directory using *open* (), provided that the file status flags and access modes do not contain O_WRONLY or O_RDWR.

## Return Value

Upon successful completion, *fchdir* () shall return 0. Otherwise, it shall return -1 and set *errno* to indicate the error. On failure the current working directory shall remain unchanged.

## Errors

The *fchdir* () function shall fail if:

**EACCES**
: Search permission is denied for the directory referenced by *fildes* .

**EBADF**
: The *fildes* argument is not an open file descriptor.

**ENOTDIR**
: The open file descriptor *fildes* does not refer to a directory.

The *fchdir* () may fail if:

**EINTR**
: A signal was caught during the execution of *fchdir* ().

**EIO**
: An I/O error occurred while reading from or writing to the file system.

*The following sections are informative.*

## Examples

None.

## Application Usage

None.

## Rationale

None.

## Future Directions

None.

## See Also

*chdir* (), the Base Definitions volume of IEEE Std 1003.1-2001, *<[unistd.h](https://linux.die.net/include/unistd.h)>*

## Copyright

Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1, 2003 Edition, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 6, Copyright © 2001-2003 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at [http://www.opengroup.org/unix/online.html](http://www.opengroup.org/unix/online.html) .

## Referenced By

**[explain_fchdir_or_die](https://linux.die.net/man/3/explain_fchdir_or_die)** (3)