---
title: dpns_chdir(3) - Linux man page
source: "https://linux.die.net/man/3/dpns_chdir"
---

# dpns_chdir(3) - Linux man page

## Name

dpns_chdir - change DPNS current directory used by the name server

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "dpns_api.h"**

**int dpns_chdir (const char *** *path* **)**

## Description

**dpns_chdir** changes the DPNS current directory used by the name server to expand DPNS pathnames not beginning with /. This current working directory is stored in a thread-safe variable in the client.

*path*
: specifies the logical pathname relative to the current DPNS directory or the full DPNS pathname.

## Return Value

This routine returns 0 if the operation was successful or -1 if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**ENOENT**
: The named directory does not exist or is a null pathname.

**EACCES**
: Search permission is denied on any component of *path* .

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

*****[castor_limits](https://linux.die.net/man/4/castor_limits)** (4)***

## Author

**LCG Grid Deployment** Team

## Referenced By

**[dpns_access](https://linux.die.net/man/3/dpns_access)** (3), **[dpns_chmod](https://linux.die.net/man/3/dpns_chmod)** (3), **[dpns_chown](https://linux.die.net/man/3/dpns_chown)** (3), **[dpns_creat](https://linux.die.net/man/3/dpns_creat)** (3), **[dpns_delete](https://linux.die.net/man/3/dpns_delete)** (3), **[dpns_getacl](https://linux.die.net/man/3/dpns_getacl)** (3), **[dpns_getcwd](https://linux.die.net/man/3/dpns_getcwd)** (3), **[dpns_getreplica](https://linux.die.net/man/3/dpns_getreplica)** (3), **[dpns_getreplicax](https://linux.die.net/man/3/dpns_getreplicax)** (3), **[dpns_mkdir](https://linux.die.net/man/3/dpns_mkdir)** (3), **[dpns_opendir](https://linux.die.net/man/3/dpns_opendir)** (3), **[dpns_opendirxg](https://linux.die.net/man/3/dpns_opendirxg)** (3), **[dpns_readlink](https://linux.die.net/man/3/dpns_readlink)** (3), **[dpns_rename](https://linux.die.net/man/3/dpns_rename)** (3), **[dpns_rmdir](https://linux.die.net/man/3/dpns_rmdir)** (3), **[dpns_setacl](https://linux.die.net/man/3/dpns_setacl)** (3), **[dpns_setatime](https://linux.die.net/man/3/dpns_setatime)** (3), **[dpns_setfsize](https://linux.die.net/man/3/dpns_setfsize)** (3), **[dpns_stat](https://linux.die.net/man/3/dpns_stat)** (3), **[dpns_statg](https://linux.die.net/man/3/dpns_statg)** (3), **[dpns_symlink](https://linux.die.net/man/3/dpns_symlink)** (3), **[dpns_undelete](https://linux.die.net/man/3/dpns_undelete)** (3), **[dpns_unlink](https://linux.die.net/man/3/dpns_unlink)** (3), **[dpns_utime](https://linux.die.net/man/3/dpns_utime)** (3)