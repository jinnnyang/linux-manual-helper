---
title: "rfio_fflush(3): flush file - Linux man page"
source: "https://linux.die.net/man/3/rfio_fflush"
---

# rfio_fflush(3) - Linux man page

## Name

rfio_fflush - flush a file

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "rfio_api.h"**

**int rfio_fflush (FILE *** *fp* **);**

## Description

**rfio_fflush** forces a write of all buffered data for the file whose descriptor **fp** is the one returned by **rfio_fopen.** The file remains open.

## Return Value

This routine returns 0 if successful, -1 if the operation failed and **serrno** is set appropriately.

## Errors

**EBADF**
: *fp* is not a valid file descriptor.

**SEBADVERSION**
: Version ID mismatch.

## See Also

*****[rfio_fopen](https://linux.die.net/man/3/rfio_fopen)** (3)***

## Author

**LCG Grid Deployment** Team