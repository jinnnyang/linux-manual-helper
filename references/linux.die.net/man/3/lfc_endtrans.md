---
title: "lfc_endtrans(3): end transaction mode - Linux man page"
source: "https://linux.die.net/man/3/lfc_endtrans"
---

# lfc_endtrans(3) - Linux man page

## Name

lfc_endtrans - end transaction mode

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "lfc_api.h"**

**int lfc_endtrans (void)**

## Description

**lfc_endtrans** ends transaction mode. If all the DB update operations between **lfc_starttrans** and **lfc_endtrans** are successful, a COMMIT is done. The connection to the Name Server is closed.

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

*****[lfc_aborttrans](https://linux.die.net/man/3/lfc_aborttrans)** (3)*** , *****[lfc_starttrans](https://linux.die.net/man/3/lfc_starttrans)** (3)***