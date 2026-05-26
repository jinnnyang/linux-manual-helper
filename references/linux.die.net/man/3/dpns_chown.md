---
title: dpns_chown(3) - Linux man page
source: "https://linux.die.net/man/3/dpns_chown"
---

# dpns_chown(3) - Linux man page

## Name

dpns_chown - change owner and group of a DPNS directory/file in the name server

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "dpns_api.h"**

**int dpns_chown (const char *** *path* **, uid_t** *new_uid* **, gid_t** *new_gid* **)**

**int dpns_lchown (const char *** *path* **, uid_t** *new_uid* **, gid_t** *new_gid* **)**

## Description

**dpns_chown** sets the owner and the group of a DPNS directory/file in the name server to the numeric values in *owner* and *group* respectively. If *owner* or *group* is specified as -1, **dpns_chown()** does not change the corresponding ID of the file.

**dpns_lchown** is identical to **dpns_chown** except for symbolic links: it does not follow the link but changes the ownership of the link itself.

*path*
: specifies the logical pathname relative to the current DPNS directory or the full DPNS pathname.

To change the owner ID, if the group ID does not change and if the caller and the new owner ID belong to that group, GRP_ADMIN privilege is needed, otherwise the caller must have ADMIN privilege in the Cupv database. To change the group ID, the effective user ID of the process must match the owner ID of the file and the new group must be in the list of groups the caller belong to or the caller must have ADMIN privilege in the Cupv database.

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

**EINVAL**
: *new_uid* or *new_gid* is invalid.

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

**[dpm-register](https://linux.die.net/man/1/dpm-register)** (1), **[dpns-chgrp](https://linux.die.net/man/1/dpns-chgrp)** (1), **[dpns-chown](https://linux.die.net/man/1/dpns-chown)** (1), **[dpns-getacl](https://linux.die.net/man/1/dpns-getacl)** (1), **[dpns-setacl](https://linux.die.net/man/1/dpns-setacl)** (1), **[dpns_stat](https://linux.die.net/man/3/dpns_stat)** (3), **[dpns_statg](https://linux.die.net/man/3/dpns_statg)** (3)