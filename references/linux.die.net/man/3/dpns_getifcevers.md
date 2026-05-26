---
title: dpns_getifcevers(3) - Linux man page
source: "https://linux.die.net/man/3/dpns_getifcevers"
---

# dpns_getifcevers(3) - Linux man page

## Name

dpns_getifcevers - get name server client version number

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "dpns_api.h"**

**int dpns_getifcevers (char *** *version* **)**

## Description

**dpns_getifcevers** gets the name server client version number.

## Options

*version*
: points at a buffer to receive the version number. The buffer must be at least 256 characters long.

## Return Value

This routine returns 0 if the operation was successful or -1 if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**EFAULT**
: *version* is a NULL pointer.