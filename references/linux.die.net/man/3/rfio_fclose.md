---
title: "rfio_fclose(3): closes file - Linux man page"
source: "https://linux.die.net/man/3/rfio_fclose"
---

# rfio_fclose(3) - Linux man page

## Name

rfio_fclose - closes a file

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "rfio_api.h"**

**int rfio_fclose (FILE *** *fd* **);**

## Description

**rfio_fclose** closes the file whose descriptor **fd** is the one returned by **rfio_fopen.**

## Return Value

This routine returns 0 if successful, -1 if the operation failed and **serrno** is set appropriately.

## Errors

**EBADF**
: *fd* is not a valid file descriptor.

**SENOSHOST**
: Host unknown.

**SENOSSERV**
: Service unknown.

**SETIMEDOUT**
: Timed out.

**SEBADVERSION**
: Version ID mismatch.

**SEINTERNAL**
: Internal error.

**SECONNDROP**
: Connection closed by remote end.

**SECOMERR**
: Communication error.

## See Also

*****[rfio_fopen](https://linux.die.net/man/3/rfio_fopen)** (3)***

## Author

**LCG Grid Deployment** Team