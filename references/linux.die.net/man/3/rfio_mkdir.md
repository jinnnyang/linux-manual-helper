---
title: "rfio_mkdir(3): create new directory - Linux man page"
source: "https://linux.die.net/man/3/rfio_mkdir"
---

# rfio_mkdir(3) - Linux man page

## Name

rfio_mkdir - create a new directory

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "rfio_api.h"**

**int rfio_mkdir (const char *** *path* **, mode_t** *mode* **);**

## Description

**rfio_mkdir** creates a new directory.

An entry is created and the directory's owner ID is set to the effective user ID of the requestor. The group ID of the directory is set to the effective group ID of the requestor.

*path*
: specifies the logical pathname relative to the current directory or the full pathname.

## Return Value

This routine returns 0 if the operation was successful or -1 if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**ENOENT**
: A component of *path* prefix does not exist or *path* is a null pathname.

**EACCES**
: Search permission is denied on a component of the *path* prefix or write permission on the parent directory is denied.

**EFAULT**
: *path* is a NULL pointer.

**EEXIST**
: *path* exists already.

**ENOTDIR**
: A component of *path* prefix is not a directory.

**ENOSPC**
: No space to store the new directory.

**ENAMETOOLONG**
: The length of *path* exceeds **CA_MAXPATHLEN** or the length of a *path* component exceeds **CA_MAXNAMELEN** .

**SENOSHOST**
: Host unknown.

**SENOSSERV**
: Service unknown.

**SECOMERR**
: Communication error.

## See Also

*****[castor_limits](https://linux.die.net/man/4/castor_limits)** (4)*** , *****[rfio_chmod](https://linux.die.net/man/3/rfio_chmod)** (3)***

## Author

**LCG Grid Deployment** Team

## Referenced By

**[rfio_rmdir](https://linux.die.net/man/3/rfio_rmdir)** (3)