---
title: lfc_entergrpmap(3) - Linux man page
source: "https://linux.die.net/man/3/lfc_entergrpmap"
---

# lfc_entergrpmap(3) - Linux man page

## Name

lfc_entergrpmap - define a new group entry in Virtual Id table

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "lfc_api.h"**

**int lfc_entergrpmap (gid_t** *gid* **, char *** *groupname* **)**

## Description

**lfc_entergrpmap** defines a new group entry in Virtual Id table.

*gid*
: specifies the Virtual Group Id. If the value is -1, the next available id is allocated.

*groupname*
: specifies the group name.

This function requires ADMIN privilege.

## Return Value

This routine returns 0 if the operation was successful or -1 if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**EACCES**
: The caller does not have ADMIN privilege.

**EFAULT**
: *groupname* is a NULL pointer.

**EEXIST**
: Group exists already.

**EINVAL**
: The length of *groupname* exceeds 255.

**SENOSHOST**
: Host unknown.

**SENOSSERV**
: Service unknown.

**SECOMERR**
: Communication error.

**ENSNACT**
: Name server is not running or is being shutdown.

## Referenced By

**[lfc-entergrpmap](https://linux.die.net/man/1/lfc-entergrpmap)** (1)