---
title: "lfc_endsess(3): end session - Linux man page"
source: "https://linux.die.net/man/3/lfc_endsess"
---

# lfc_endsess(3) - Linux man page

## Name

lfc_endsess - end session

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "lfc_api.h"**

**int lfc_endsess (void)**

## Description

**lfc_endsess** ends session. The connection to the Name Server is closed.

## Return Value

This routine returns 0 if the operation was successful or -1 if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**SENOSHOST**
: Host unknown.

**SENOSSERV**
: Service unknown.

**SECOMERR**
: Communication error.

**ENSNACT**
: Name server is not running or is being shutdown.

## See Also

*****[lfc_startsess](https://linux.die.net/man/3/lfc_startsess)** (3)***