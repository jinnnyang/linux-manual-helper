---
title: dpns_ping(3) - Linux man page
source: "https://linux.die.net/man/3/dpns_ping"
---

# dpns_ping(3) - Linux man page

## Name

dpns_ping - check if name server is alive and return its version number

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "dpns_api.h"**

**int dpns_ping (char *** *server* **, char *** *info* **)**

## Description

**dpns_ping** checks if the name server is alive and returns its version number.

## Options

*server*
: specifies the DPNS Name Server hostname. If NULL, the DPNS_HOST environment variable is used.

*info*
: points at a buffer to receive the information (currently the version number). The buffer must be at least 256 characters long.

## Return Value

This routine returns 0 if the operation was successful or -1 if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**EFAULT**
: *info* is a NULL pointer.

**SENOSHOST**
: Host unknown.

**SENOSSERV**
: Service unknown.

**SECOMERR**
: Communication error.

**ENSNACT**
: Name server is not running or is being shutdown.