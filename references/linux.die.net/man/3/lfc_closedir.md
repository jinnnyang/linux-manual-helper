---
title: lfc_closedir(3) - Linux man page
source: "https://linux.die.net/man/3/lfc_closedir"
---

# lfc_closedir(3) - Linux man page

## Name

lfc_closedir - close LFC directory opened by **lfc_opendir** in the name server

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "lfc_api.h"**

**int lfc_closedir (lfc_DIR *** *dirp* **)**

## Description

**lfc_closedir** closes the LFC directory opened by **lfc_opendir** in the name server and frees the **lfc_DIR** structure pointed by *dirp* .

*dirp*
: specifies the pointer value returned by **lfc_opendir** .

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

*****[lfc_opendirg](https://linux.die.net/man/3/lfc_opendirg)** (3)*** , *****[lfc_readdir](https://linux.die.net/man/3/lfc_readdir)** (3)*** **, ***[lfc_readdirg](https://linux.die.net/man/3/lfc_readdirg)** (3)*** , *****[lfc_rewinddir](https://linux.die.net/man/3/lfc_rewinddir)** (3)***

## Author

**LCG Grid Deployment** Team

## Referenced By

**[lfc_opendir](https://linux.die.net/man/3/lfc_opendir)** (3), **[lfc_readdirc](https://linux.die.net/man/3/lfc_readdirc)** (3), **[lfc_readdirxc](https://linux.die.net/man/3/lfc_readdirxc)** (3), **[lfc_readdirxp](https://linux.die.net/man/3/lfc_readdirxp)** (3), **[lfc_readdirxr](https://linux.die.net/man/3/lfc_readdirxr)** (3)