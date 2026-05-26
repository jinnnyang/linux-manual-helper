---
title: lfc_rewinddir(3) - Linux man page
source: "https://linux.die.net/man/3/lfc_rewinddir"
---

# lfc_rewinddir(3) - Linux man page

## Name

lfc_rewinddir - reset position to the beginning of a LFC directory opened by **lfc_opendir** in the name server

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "lfc_api.h"**

**void lfc_rewinddir (lfc_DIR *** *dirp* **)**

## Description

**lfc_rewinddir** resets the position to the beginning of a LFC directory opened by **lfc_opendir** in the name server.

*dirp*
: specifies the pointer value returned by **lfc_opendir** .

## See Also

*****[lfc_closedir](https://linux.die.net/man/3/lfc_closedir)** (3)*** , *****[lfc_opendirg](https://linux.die.net/man/3/lfc_opendirg)** (3)*** , *****[lfc_readdir](https://linux.die.net/man/3/lfc_readdir)** (3)*** **, ***[lfc_readdirg](https://linux.die.net/man/3/lfc_readdirg)** (3)***

## Author

**LCG Grid Deployment** Team

## Referenced By

**[lfc_opendir](https://linux.die.net/man/3/lfc_opendir)** (3), **[lfc_readdirc](https://linux.die.net/man/3/lfc_readdirc)** (3), **[lfc_readdirxc](https://linux.die.net/man/3/lfc_readdirxc)** (3), **[lfc_readdirxp](https://linux.die.net/man/3/lfc_readdirxp)** (3), **[lfc_readdirxr](https://linux.die.net/man/3/lfc_readdirxr)** (3)