---
title: dpm_rmfs(3) - Linux man page
source: "https://linux.die.net/man/3/dpm_rmfs"
---

# dpm_rmfs(3) - Linux man page

## Name

dpm_rmfs - remove a filesystem from a disk pool definition

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "dpm_api.h"**

**int dpm_rmfs (char *** *server* **, char *** *fs* **)**

## Description

**dpm_rmfs** removes a filesystem from a disk pool definition.

*server*
: specifies the host name of the disk server where this filesystem is mounted.

*fs*
: specifies the mount point of the dedicated filesystem.

This function requires ADMIN privilege.

## Return Value

This routine returns 0 if the operation was successful or -1 if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**ENOENT**
: Filesystem does not exist.

**EACCES**
: The caller does not have ADMIN privilege.

**EFAULT**
: *server* or *fs* is a NULL pointer.

**EINVAL**
: The length of *server* exceeds **CA_MAXHOSTNAMELEN** or the length of *fs* exceeds 79.

**SENOSHOST**
: Host unknown.

**SEINTERNAL**
: Database error.

**SECOMERR**
: Communication error.

## Referenced By

**[dpm-rmfs](https://linux.die.net/man/1/dpm-rmfs)** (1)