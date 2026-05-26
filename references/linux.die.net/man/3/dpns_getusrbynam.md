---
title: dpns_getusrbynam(3) - Linux man page
source: "https://linux.die.net/man/3/dpns_getusrbynam"
---

# dpns_getusrbynam(3) - Linux man page

## Name

dpns_getusrbynam - get virtual uid associated with a given user name

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "dpns_api.h"**

**int dpns_getusrbynam (char *** *username* **, uid_t *** *uid* **)**

## Description

**dpns_getusrbynam** gets the virtual uid associated with a given user name.

*username*
: specifies the user name. It must be at most 255 characters long.

*uid*
: specifies the address of a buffer to receive the Virtual User Id.

## Return Value

This routine returns 0 if the operation was successful or -1 if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**EFAULT**
: *username* or *uid* is a NULL pointer.

**EINVAL**
: This user name does not exist in the internal mapping table or the length of *username* exceeds 255.

**SENOSHOST**
: Host unknown.

**SENOSSERV**
: Service unknown.

**SECOMERR**
: Communication error.

**ENSNACT**
: Name server is not running or is being shutdown.

## Referenced By

**[dpns-listusrmap](https://linux.die.net/man/1/dpns-listusrmap)** (1)