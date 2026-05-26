---
title: lfc_rmdir(3) - Linux man page
source: "https://linux.die.net/man/3/lfc_rmdir"
---

# lfc_rmdir(3) - Linux man page

## Name

lfc_rmdir - remove a LFC directory in the name server

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "lfc_api.h"**

**int lfc_rmdir (const char *** *path* **)**

## Description

**lfc_rmdir** removes a LFC directory in the name server if it is empty.

*path*
: specifies the logical pathname relative to the current LFC directory or the full LFC pathname.

## Return Value

This routine returns 0 if the operation was successful or -1 if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**ENOENT**
: The named directory does not exist or is a null pathname.

**EACCES**
: Search permission is denied on a component of the *path* prefix or write permission is denied on the parent directory or the parent has the sticky bit S_ISVTX set and

the effective user ID of the requestor does not match the owner ID of the directory and

the effective user ID of the requestor does not match the owner ID of the parent directory and

the requestor does not have ADMIN privilege in the Cupv database.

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

**ENSNACT**
: Name server is not running or is being shutdown.

## See Also

*****[castor_limits](https://linux.die.net/man/4/castor_limits)** (4)*** , *****[lfc_chdir](https://linux.die.net/man/3/lfc_chdir)** (3)*** , *****[lfc_mkdirg](https://linux.die.net/man/3/lfc_mkdirg)** (3)*** , *****Cupvlist** (1)***

## Author

**LCG Grid Deployment** Team

## Referenced By

**[lfc-rm](https://linux.die.net/man/1/lfc-rm)** (1), **[lfc_unlink](https://linux.die.net/man/3/lfc_unlink)** (3)