---
title: lfc_getcomment(3) - Linux man page
source: "https://linux.die.net/man/3/lfc_getcomment"
---

# lfc_getcomment(3) - Linux man page

## Name

lfc_getcomment - get the comment associated with a LFC file/directory in the name server

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "lfc_api.h"**

**int lfc_getcomment (const char *** *path* **, char *** *comment* **)**

## Description

**lfc_getcomment** gets the comment associated with a LFC file/directory in the name server.

*path*
: specifies the logical pathname relative to the current LFC directory or the full LFC pathname.

*comment*
: points at a buffer to receive the comment. The buffer must be at least CA_MAXCOMMENTLEN+1 characters long.

## Return Value

This routine returns 0 if the operation was successful or -1 if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**ENOENT**
: The named directory does not exist or is a null pathname or there is no comment associated with this path.

**EACCES**
: Search permission is denied on a component of the *path* prefix or the caller effective user ID does not match the owner ID of the file or read permission on the file/directory itself is denied.

**EFAULT**
: *path* or *comment* is a NULL pointer.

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

*****[castor_limits](https://linux.die.net/man/4/castor_limits)** (4)*** , *****[lfc_chdir](https://linux.die.net/man/3/lfc_chdir)** (3)***

## Author

**LCG Grid Deployment** Team

## Referenced By

**[lfc_perl](https://linux.die.net/man/3/lfc_perl)** (3), **[lfc_python](https://linux.die.net/man/3/lfc_python)** (3)