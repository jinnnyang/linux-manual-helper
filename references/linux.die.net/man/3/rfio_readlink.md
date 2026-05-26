---
title: "rfio_readlink(3): content of symbolic link - Linux man page"
source: "https://linux.die.net/man/3/rfio_readlink"
---

# rfio_readlink(3) - Linux man page

## Name

rfio_readlink - get the content of a symbolic link

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "rfio_api.h"**

**int rfio_readlink (const char *** *path* **, char *** *buf* **, int** *length* **)**

## Description

**rfio_readlink** gets the content of the symbolic link identified by *path* .

*buf* content is not null terminated.  
Symbolic link content can be truncated to *length* if *buf* is too small.

## Return Value

This routine returns the count of bytes placed in *buf* if the operation was successful or -1 if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**ENOENT**
: *path* does not exist.

**ENOMEM**
: Insufficient memory.

**EACCES**
: Search permission is denied on a component of the *path* prefix.

**EFAULT**
: *path* or *buf* is a NULL pointer.

**ENOTDIR**
: A component of the *path* prefix is not a directory.

**EINVAL**
: *path* is not a symbolic link or *length* is not positive.

**ENAMETOOLONG**
: The length of *path* exceeds **CA_MAXPATHLEN** or the length of a path component exceeds **CA_MAXNAMELEN** .

**SENOSHOST**
: Host unknown.

**SENOSSERV**
: Service unknown.

**SECOMERR**
: Communication error.

**SEOPNOTSUP**
: Not supported on Windows.

## See Also

*****[castor_limits](https://linux.die.net/man/4/castor_limits)** (4)*** , *****[rfio_symlink](https://linux.die.net/man/3/rfio_symlink)** (3)*** , *****[rfio_unlink](https://linux.die.net/man/3/rfio_unlink)** (3)***

## Author

**LCG Grid Deployment** Team