---
title: dpns_readlink(3) - Linux man page
source: "https://linux.die.net/man/3/dpns_readlink"
---

# dpns_readlink(3) - Linux man page

## Name

dpns_readlink - read value of a symbolic link in the DPNS Name Server

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "dpns_api.h"**

**int dpns_readlink (const char *** *path* **, char *** *buf* **, size_t** *bufsiz* **)**

## Description

**dpns_readlink** reads the value of a symbolic link in the DPNS Name Server.

*path*
: specifies the link name relative to the current DPNS directory or the full DPNS pathname.

*buf*
: points at a buffer to receive the value.

*bufsiz*
: gives the buffer size.

## Return Value

This routine returns the number of characters put in the buffer if the operation was successful or -1 if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**ENOENT**
: The named link does not exist or is a null pathname.

**EACCES**
: Search permission is denied on a component of the *path* prefix.

**EFAULT**
: *path* or *buf* is a NULL pointer.

**ENOTDIR**
: A component of *path* prefix is not a directory.

**EINVAL**
: *path* is not a symbolic link.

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

*****[castor_limits](https://linux.die.net/man/4/castor_limits)** (4)*** , *****[dpns_chdir](https://linux.die.net/man/3/dpns_chdir)** (3)*** , *****[dpns_stat](https://linux.die.net/man/3/dpns_stat)** (3)*** **, ***[dpns_statg](https://linux.die.net/man/3/dpns_statg)** (3)*** , *****[dpns_symlink](https://linux.die.net/man/3/dpns_symlink)** (3)***

## Author

**LCG Grid Deployment** Team

## Referenced By

**[dpm_python](https://linux.die.net/man/3/dpm_python)** (3)