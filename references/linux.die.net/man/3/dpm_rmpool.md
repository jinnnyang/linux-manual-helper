---
title: "dpm_rmpool(3): remove disk pool definition - Linux man page"
source: "https://linux.die.net/man/3/dpm_rmpool"
---

# dpm_rmpool(3) - Linux man page

## Name

dpm_rmpool - remove a disk pool definition

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "dpm_api.h"**

**int dpm_rmpool (char *** *poolname* **)**

## Description

**dpm_rmpool** removes a disk pool definition.

*poolname*
: specifies the disk pool name.

This function requires ADMIN privilege.

## Return Value

This routine returns 0 if the operation was successful or -1 if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**ENOENT**
: Pool does not exist.

**EACCES**
: The caller does not have ADMIN privilege.

**EFAULT**
: *poolname* is a NULL pointer.

**EEXIST**
: Space token still associated with *poolname* .

**EINVAL**
: The length of *poolname* exceeds **CA_MAXPOOLNAMELEN** .

**SENOSHOST**
: Host unknown.

**SEINTERNAL**
: Database error.

**SECOMERR**
: Communication error.

## Referenced By

**[dpm-rmpool](https://linux.die.net/man/1/dpm-rmpool)** (1)