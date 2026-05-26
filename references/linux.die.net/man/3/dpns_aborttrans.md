---
title: "dpns_aborttrans(3): abort transaction - Linux man page"
source: "https://linux.die.net/man/3/dpns_aborttrans"
---

# dpns_aborttrans(3) - Linux man page

## Name

dpns_aborttrans - abort a transaction

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "dpns_api.h"**

**int dpns_aborttrans (void)**

## Description

**dpns_aborttrans** aborts a transaction. A ROLLBACK is executed for all updates done since **dpns_starttrans** . The connection to the Name Server is closed.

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

*****[dpns_endtrans](https://linux.die.net/man/3/dpns_endtrans)** (3)*** , *****[dpns_starttrans](https://linux.die.net/man/3/dpns_starttrans)** (3)***