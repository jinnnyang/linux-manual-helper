---
title: dpns_chmod(3) - Linux man pagetemutemu
source: "https://linux.die.net/man/3/dpns_chmod"
---

# dpns_chmod(3) - Linux man page

## Name

dpns_chmod - change access mode of a DPNS directory/file in the name server

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "dpns_api.h"**

**int dpns_chmod (const char *** *path* **, mode_t** *mode* **)**

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESECWa90wZYfNT7ggCLFGIuzU&pixel=true) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSPTgJbk5Xai6gKmja5uIj6X0vjIO9hhmafALwhpXxvoHTeLCn1z0RosEJ1HTiHoHachtgTVHPjdXA7s8KZCZC5aSHw0Q) **dpns_chmod** sets the access permission portion of the mode of a DPNS directory/file in the name server to the bit pattern in *mode.*

*path*
: specifies the logical pathname relative to the current DPNS directory or the full DPNS pathname.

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

*****[castor_limits](https://linux.die.net/man/4/castor_limits)** (4)*** , *****[dpns_chdir](https://linux.die.net/man/3/dpns_chdir)** (3)*** , *****Cupvlist** (1)***

## Author

**LCG Grid Deployment** Team

## Referenced By

**[dpm-register](https://linux.die.net/man/1/dpm-register)** (1), **[dpns-chmod](https://linux.die.net/man/1/dpns-chmod)** (1), **[dpns-getacl](https://linux.die.net/man/1/dpns-getacl)** (1), **[dpns-ls](https://linux.die.net/man/1/dpns-ls)** (1), **[dpns-mkdir](https://linux.die.net/man/1/dpns-mkdir)** (1), **[dpns-setacl](https://linux.die.net/man/1/dpns-setacl)** (1), **[dpns_access](https://linux.die.net/man/3/dpns_access)** (3), **[dpns_accessr](https://linux.die.net/man/3/dpns_accessr)** (3), **[dpns_creat](https://linux.die.net/man/3/dpns_creat)** (3), **[dpns_getacl](https://linux.die.net/man/3/dpns_getacl)** (3), **[dpns_mkdir](https://linux.die.net/man/3/dpns_mkdir)** (3), **[dpns_rename](https://linux.die.net/man/3/dpns_rename)** (3), **[dpns_setacl](https://linux.die.net/man/3/dpns_setacl)** (3), **[dpns_stat](https://linux.die.net/man/3/dpns_stat)** (3), **[dpns_statg](https://linux.die.net/man/3/dpns_statg)** (3), **[dpns_symlink](https://linux.die.net/man/3/dpns_symlink)** (3), **[dpns_umask](https://linux.die.net/man/3/dpns_umask)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESECWa90wZYfNT7ggCLFGIuzU&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQWrARyytUD3fhOPxsgW98pAl4GlWoxFAW_MgWk32YoQGvzc9y5qYUd3Nfry_9ETGzSoNSnTLKhq6JI9nMXrifOGXXnvA)