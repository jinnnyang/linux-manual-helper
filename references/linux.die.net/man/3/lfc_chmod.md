---
title: lfc_chmod(3) - Linux man page
source: "https://linux.die.net/man/3/lfc_chmod"
---

# lfc_chmod(3) - Linux man page

## Name

lfc_chmod - change access mode of a LFC directory/file in the name server

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "lfc_api.h"**

**int lfc_chmod (const char *** *path* **, mode_t** *mode* **)**

## Description

**lfc_chmod** sets the access permission portion of the mode of a LFC directory/file in the name server to the bit pattern in *mode.*

*path*
: specifies the logical pathname relative to the current LFC directory or the full LFC pathname.

*mode*
: 
  is constructed by OR'ing the bits defined in < **sys/stat.h** > under Unix or **"statbits.h"** under Windows/NT:
  
  > **S_ISUID 0004000** set user ID on execution  
  > **S_ISGID 0002000** set group ID on execution  
  > **S_ISVTX 0001000** sticky bit  
  > **S_IRUSR 0000400** read by owner  
  > **S_IWUSR 0000200** write by owner  
  > **S_IXUSR 0000100** execute/search by owner  
  > **S_IRGRP 0000040** read by group  
  > **S_IWGRP 0000020** write by group  
  > **S_IXGRP 0000010** execute/search by group  
  > **S_IROTH 0000004** read by others  
  > **S_IWOTH 0000002** write by others  
  > **S_IXOTH 0000001**

execute/search by others

The effective user ID of the process must match the owner of the file or the caller must have ADMIN privilege in the Cupv database. If a directory is writable and has the sticky bit set, files/directories within that directory can be removed or renamed only if:

> the effective user ID of the requestor matches the owner ID of the file or
> 
> the effective user ID of the requestor matches the owner ID of the directory or
> 
> the file is writable by the requestor or
> 
> the requestor has ADMIN privilege in the Cupv database.

## Return Value

This routine returns 0 if the operation was successful or -1 if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**EPERM**
: The effective user ID does not match the owner of the file and the caller does not have ADMIN privilege in the Cupv database.

**ENOENT**
: The named file/directory does not exist or is a null pathname.

**EACCES**
: Search permission is denied on a component of the *path* prefix.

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

*****[castor_limits](https://linux.die.net/man/4/castor_limits)** (4)*** , *****[lfc_chdir](https://linux.die.net/man/3/lfc_chdir)** (3)*** , *****Cupvlist** (1)***

## Author

**LCG Grid Deployment** Team

## Referenced By

**[lfc-chmod](https://linux.die.net/man/1/lfc-chmod)** (1), **[lfc-getacl](https://linux.die.net/man/1/lfc-getacl)** (1), **[lfc-ls](https://linux.die.net/man/1/lfc-ls)** (1), **[lfc-mkdir](https://linux.die.net/man/1/lfc-mkdir)** (1), **[lfc-setacl](https://linux.die.net/man/1/lfc-setacl)** (1), **[lfc_access](https://linux.die.net/man/3/lfc_access)** (3), **[lfc_accessr](https://linux.die.net/man/3/lfc_accessr)** (3), **[lfc_creatg](https://linux.die.net/man/3/lfc_creatg)** (3), **[lfc_getacl](https://linux.die.net/man/3/lfc_getacl)** (3), **[lfc_mkdir](https://linux.die.net/man/3/lfc_mkdir)** (3), **[lfc_mkdirg](https://linux.die.net/man/3/lfc_mkdirg)** (3), **[lfc_rename](https://linux.die.net/man/3/lfc_rename)** (3), **[lfc_setacl](https://linux.die.net/man/3/lfc_setacl)** (3), **[lfc_stat](https://linux.die.net/man/3/lfc_stat)** (3), **[lfc_statg](https://linux.die.net/man/3/lfc_statg)** (3), **[lfc_symlink](https://linux.die.net/man/3/lfc_symlink)** (3), **[lfc_umask](https://linux.die.net/man/3/lfc_umask)** (3)