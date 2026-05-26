---
title: "rfio_rmdir(3): remove directory - Linux man page"
source: "https://linux.die.net/man/3/rfio_rmdir"
---

# rfio_rmdir(3) - Linux man page

## Name

rfio_rmdir - remove a directory

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "rfio_api.h"**

**int rfio_rmdir (const char *** *path* **);**

## Description

**rfio_rmdir** removes a directory if it is empty.

*path*
: specifies the logical pathname relative to the current directory or the full pathname.

## Return Value

This routine returns 0 if the operation was successful or -1 if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**ENOENT**
: The named directory does not exist or is a null pathname.

**EACCES**
: Search permission is denied on a component of the *path* prefix or write permission is denied on the parent directory or the parent has the sticky bit S_ISVTX set and

the effective user ID of the requestor does not match the owner ID of the directory and

the effective user ID of the requestor does not match the owner ID of the parent directory and

the requestor is not super-user.

**EFAULT**
: *path* is a NULL pointer.

**EEXIST**
: The named directory is not empty.

**ENOTDIR**
: A component of *path* prefix is not a directory.

**EINVAL**
: *path* is the current directory.

**ENAMETOOLONG**
: The length of *path* exceeds **CA_MAXPATHLEN** or the length of a *path* component exceeds **CA_MAXNAMELEN** .

**SENOSHOST**
: Host unknown.

**SENOSSERV**
: Service unknown.

**SECOMERR**
: Communication error.

## See Also

*****[castor_limits](https://linux.die.net/man/4/castor_limits)** (4)*** , *****[rfio_mkdir](https://linux.die.net/man/3/rfio_mkdir)** (3)***

## Author

**LCG Grid Deployment** Team

## Referenced By

**[rfio_unlink](https://linux.die.net/man/3/rfio_unlink)** (3)