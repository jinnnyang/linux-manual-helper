---
title: lfc_chdir(3) - Linux man page
source: "https://linux.die.net/man/3/lfc_chdir"
---

# lfc_chdir(3) - Linux man page

## Name

lfc_chdir - change LFC current directory used by the name server

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "lfc_api.h"**

**int lfc_chdir (const char *** *path* **)**

## Description

**lfc_chdir** changes the LFC current directory used by the name server to expand LFC pathnames not beginning with /. This current working directory is stored in a thread-safe variable in the client.

*path*
: specifies the logical pathname relative to the current LFC directory or the full LFC pathname.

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

**[lfc_access](https://linux.die.net/man/3/lfc_access)** (3), **[lfc_chmod](https://linux.die.net/man/3/lfc_chmod)** (3), **[lfc_chown](https://linux.die.net/man/3/lfc_chown)** (3), **[lfc_creatg](https://linux.die.net/man/3/lfc_creatg)** (3), **[lfc_delcomment](https://linux.die.net/man/3/lfc_delcomment)** (3), **[lfc_delete](https://linux.die.net/man/3/lfc_delete)** (3), **[lfc_getacl](https://linux.die.net/man/3/lfc_getacl)** (3), **[lfc_getcomment](https://linux.die.net/man/3/lfc_getcomment)** (3), **[lfc_getcwd](https://linux.die.net/man/3/lfc_getcwd)** (3), **[lfc_getlinks](https://linux.die.net/man/3/lfc_getlinks)** (3), **[lfc_getreplica](https://linux.die.net/man/3/lfc_getreplica)** (3), **[lfc_getreplicas](https://linux.die.net/man/3/lfc_getreplicas)** (3), **[lfc_getreplicasl](https://linux.die.net/man/3/lfc_getreplicasl)** (3), **[lfc_getreplicass](https://linux.die.net/man/3/lfc_getreplicass)** (3), **[lfc_getreplicax](https://linux.die.net/man/3/lfc_getreplicax)** (3), **[lfc_mkdir](https://linux.die.net/man/3/lfc_mkdir)** (3), **[lfc_mkdirg](https://linux.die.net/man/3/lfc_mkdirg)** (3), **[lfc_opendir](https://linux.die.net/man/3/lfc_opendir)** (3), **[lfc_opendirg](https://linux.die.net/man/3/lfc_opendirg)** (3), **[lfc_readlink](https://linux.die.net/man/3/lfc_readlink)** (3), **[lfc_rename](https://linux.die.net/man/3/lfc_rename)** (3), **[lfc_rmdir](https://linux.die.net/man/3/lfc_rmdir)** (3), **[lfc_setacl](https://linux.die.net/man/3/lfc_setacl)** (3), **[lfc_setatime](https://linux.die.net/man/3/lfc_setatime)** (3), **[lfc_setcomment](https://linux.die.net/man/3/lfc_setcomment)** (3), **[lfc_setfsize](https://linux.die.net/man/3/lfc_setfsize)** (3), **[lfc_stat](https://linux.die.net/man/3/lfc_stat)** (3), **[lfc_statg](https://linux.die.net/man/3/lfc_statg)** (3), **[lfc_symlink](https://linux.die.net/man/3/lfc_symlink)** (3), **[lfc_undelete](https://linux.die.net/man/3/lfc_undelete)** (3), **[lfc_unlink](https://linux.die.net/man/3/lfc_unlink)** (3), **[lfc_utime](https://linux.die.net/man/3/lfc_utime)** (3)