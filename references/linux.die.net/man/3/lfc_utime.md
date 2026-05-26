---
title: lfc_utime(3) - Linux man page
source: "https://linux.die.net/man/3/lfc_utime"
---

# lfc_utime(3) - Linux man page

## Name

lfc_utime - set last access and modification times

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "lfc_api.h"**

**int lfc_utime (const char *** *path* **, struct utimbuf *** *times* **)**

## Description

**lfc_utime** sets last access and modification times.

*path*
: specifies the logical pathname relative to the current LFC directory or the full LFC pathname.

If *times* is NULL, the access and modification times are set to the current time else they are set to the **utimbuf** structure member values. ctime is set to current time.

## Return Value

This routine returns 0 if the operation was successful or -1 if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**EPERM**
: *times* is not NULL and the caller effective user ID does not match the owner ID of the file and the caller does not have ADMIN privilege in the Cupv database.

**ENOENT**
: A component of *path* prefix does not exist or *path* is a null pathname.

**EACCES**
: Search permission is denied on a component of the *path* prefix or the caller effective user ID does not match the owner ID of the file or write permission on the file itself is denied and *times* is NULL.

**EFAULT**
: *path* is a NULL pointer.

**ENOTDIR**
: A component of *path* prefix is not a directory.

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

*****[castor_limits](https://linux.die.net/man/4/castor_limits)** (4)*** , *****[lfc_chdir](https://linux.die.net/man/3/lfc_chdir)** (3)*** , *****[lfc_statg](https://linux.die.net/man/3/lfc_statg)** (3)*** , *****Cupvlist** (1)***

## Author

**LCG Grid Deployment** Team