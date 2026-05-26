---
title: lfc_umask(3) - Linux man page
source: "https://linux.die.net/man/3/lfc_umask"
---

# lfc_umask(3) - Linux man page

## Name

lfc_umask - set and get LFC file creation mask used by the name server

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "lfc_api.h"**

**mode_t lfc_umask (mode_t** *cmask* **)**

## Description

**lfc_umask** sets the LFC file creation mask used by the name server to *cmask* and returns the previous value of the mask. The current mask is stored in a thread-safe variable in the client. Only the access permission bits of *cmask* are used.

## See Also

*****[lfc_chmod](https://linux.die.net/man/3/lfc_chmod)** (3)*** , *****[lfc_creatg](https://linux.die.net/man/3/lfc_creatg)** (3)*** , *****[lfc_mkdirg](https://linux.die.net/man/3/lfc_mkdirg)** (3)*** , *****[lfc_statg](https://linux.die.net/man/3/lfc_statg)** (3)***

## Author

**LCG Grid Deployment** Team

## Referenced By

**[lfc-mkdir](https://linux.die.net/man/1/lfc-mkdir)** (1), **[lfc_mkdir](https://linux.die.net/man/3/lfc_mkdir)** (3)