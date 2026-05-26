---
title: lfc_getusrbyuid(3) - Linux man page
source: "https://linux.die.net/man/3/lfc_getusrbyuid"
---

# lfc_getusrbyuid(3) - Linux man page

## Name

lfc_getusrbyuid - get user name associated with a given virtual uid

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "lfc_api.h"**

**int lfc_getusrbyuid (uid_t** *uid* **, char *** *username* **)**

## Description

**lfc_getusrbyuid** gets the user name associated with a given virtual uid.

*uid*
: specifies the Virtual User Id.

*username*
: points at a buffer to receive the associated user name. The buffer must be at least 256 characters long.

## Return Value

This routine returns 0 if the operation was successful or -1 if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**EFAULT**
: *username* is a NULL pointer.

**EINVAL**
: This uid does not exist in the internal mapping table.

**SENOSHOST**
: Host unknown.

**SENOSSERV**
: Service unknown.

**SECOMERR**
: Communication error.

**ENSNACT**
: Name server is not running or is being shutdown.

## Referenced By

**[lfc-listusrmap](https://linux.die.net/man/1/lfc-listusrmap)** (1)