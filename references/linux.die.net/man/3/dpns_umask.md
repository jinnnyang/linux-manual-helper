---
title: dpns_umask(3) - Linux man page
source: "https://linux.die.net/man/3/dpns_umask"
---

# dpns_umask(3) - Linux man page

## Name

dpns_umask - set and get DPNS file creation mask used by the name server

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "dpns_api.h"**

**mode_t dpns_umask (mode_t** *cmask* **)**

## Description

**dpns_umask** sets the DPNS file creation mask used by the name server to *cmask* and returns the previous value of the mask. The current mask is stored in a thread-safe variable in the client. Only the access permission bits of *cmask* are used.

## See Also

*****[dpns_chmod](https://linux.die.net/man/3/dpns_chmod)** (3)*** , *****[dpns_creat](https://linux.die.net/man/3/dpns_creat)** (3)*** , *****[dpns_mkdir](https://linux.die.net/man/3/dpns_mkdir)** (3)*** , *****[dpns_stat](https://linux.die.net/man/3/dpns_stat)** (3)*** **, ***[dpns_statg](https://linux.die.net/man/3/dpns_statg)** (3)***

## Author

**LCG Grid Deployment** Team

## Referenced By

**[dpns-mkdir](https://linux.die.net/man/1/dpns-mkdir)** (1)