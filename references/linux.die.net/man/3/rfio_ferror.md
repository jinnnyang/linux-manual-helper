---
title: "rfio_ferror(3): checks file status - Linux man page"
source: "https://linux.die.net/man/3/rfio_ferror"
---

# rfio_ferror(3) - Linux man page

## Name

rfio_ferror, rfio_eof - checks file status

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "rfio_api.h"**

**int rfio_ferror (FILE *** *fp* **);**  
**int rfio_feof (FILE *** *fp* **);**

## Description

**rfio_ferror** tests the error indicator for the file whose descriptor **fp** is the one returned by **rfio_fopen.**

**rfio_feof** tests the end-of-file indicator for the file whose descriptor **fp** is the one returned by **rfio_fopen.**

## Return Value

This routine returns >0 if set, 0 if not set, -1 if the operation failed and **serrno** is set appropriately.

## Errors

**EBADF**
: *fp* is not a valid file descriptor.

**SEBADVERSION**
: Version ID mismatch.

## See Also

*****[rfio_fopen](https://linux.die.net/man/3/rfio_fopen)** (3)***

## Author

**LCG Grid Deployment** Team