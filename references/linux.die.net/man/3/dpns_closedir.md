---
title: dpns_closedir(3) - Linux man page
source: "https://linux.die.net/man/3/dpns_closedir"
---

# dpns_closedir(3) - Linux man page

## Name

dpns_closedir - close DPNS directory opened by **dpns_opendir** in the name server

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "dpns_api.h"**

**int dpns_closedir (dpns_DIR *** *dirp* **)**

## Description

**dpns_closedir** closes the DPNS directory opened by **dpns_opendir** in the name server and frees the **dpns_DIR** structure pointed by *dirp* .

*dirp*
: specifies the pointer value returned by **dpns_opendir** .

## Return Value

This routine returns 0 if the operation was successful or -1 if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**EBADF**
: File descriptor in DIR structure is invalid.

**EFAULT**
: *dirp* is a NULL pointer.

**SENOSSERV**
: Service unknown.

**SECOMERR**
: Communication error.

**ENSNACT**
: Name server is not running or is being shutdown.

## See Also

*****[dpns_opendir](https://linux.die.net/man/3/dpns_opendir)** (3)*** , *****[dpns_readdir](https://linux.die.net/man/3/dpns_readdir)** (3)*** **, ***[dpns_readdirx](https://linux.die.net/man/3/dpns_readdirx)** (3)*** , *****[dpns_rewinddir](https://linux.die.net/man/3/dpns_rewinddir)** (3)***

## Author

**LCG Grid Deployment** Team

## Referenced By

**[dpns_opendirxg](https://linux.die.net/man/3/dpns_opendirxg)** (3), **[dpns_readdirg](https://linux.die.net/man/3/dpns_readdirg)** (3), **[dpns_readdirxp](https://linux.die.net/man/3/dpns_readdirxp)** (3), **[dpns_readdirxr](https://linux.die.net/man/3/dpns_readdirxr)** (3)