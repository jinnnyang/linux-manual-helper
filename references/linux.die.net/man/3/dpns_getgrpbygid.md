---
title: dpns_getgrpbygid(3) - Linux man page
source: "https://linux.die.net/man/3/dpns_getgrpbygid"
---

# dpns_getgrpbygid(3) - Linux man page

## Name

dpns_getgrpbygid - get group name associated with a given virtual gid

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "dpns_api.h"**

**int dpns_getgrpbygid (gid_t** *gid* **, char *** *groupname* **)**

## Description

**dpns_getgrpbygid** gets the group name associated with a given virtual gid.

*gid*
: specifies the Virtual Group Id.

*groupname*
: points at a buffer to receive the associated group name. The buffer must be at least 256 characters long.

## Return Value

This routine returns 0 if the operation was successful or -1 if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**EFAULT**
: *groupname* is a NULL pointer.

**EINVAL**
: This gid does not exist in the internal mapping table.

**SENOSHOST**
: Host unknown.

**SENOSSERV**
: Service unknown.

**SECOMERR**
: Communication error.

**ENSNACT**
: Name server is not running or is being shutdown.

## Referenced By

**[dpns-listgrpmap](https://linux.die.net/man/1/dpns-listgrpmap)** (1)