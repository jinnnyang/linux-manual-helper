---
title: lfc_setcomment(3) - Linux man page
source: "https://linux.die.net/man/3/lfc_setcomment"
---

# lfc_setcomment(3) - Linux man page

## Name

lfc_setcomment - add/replace a comment associated with a LFC file/directory in the name server

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "lfc_api.h"**

**int lfc_setcomment (const char *** *path* **, char *** *comment* **)**

## Description

**lfc_setcomment** adds/replaces a comment associated with a LFC file/directory in the name server.

*path*
: specifies the logical pathname relative to the current LFC directory or the full LFC pathname.

## Return Value

This routine returns 0 if the operation was successful or -1 if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**ENOENT**
: The named directory does not exist or is a null pathname.

**EACCES**
: Search permission is denied on a component of the *path* prefix or the caller effective user ID does not match the owner ID of the file or write permission on the file/directory itself is denied.

**EFAULT**
: *path* or *comment* is a NULL pointer.

**EINVAL**
: The length of *comment* exceeds **CA_MAXCOMMENTLEN** .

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

*****[castor_limits](https://linux.die.net/man/4/castor_limits)** (4)*** , *****[lfc_chdir](https://linux.die.net/man/3/lfc_chdir)** (3)*** , *****Cupvlist** (1)***

## Author

**LCG Grid Deployment** Team

## Referenced By

**[lfc-setcomment](https://linux.die.net/man/1/lfc-setcomment)** (1), **[lfc_delcomment](https://linux.die.net/man/3/lfc_delcomment)** (3), **[lfc_readdirxc](https://linux.die.net/man/3/lfc_readdirxc)** (3)