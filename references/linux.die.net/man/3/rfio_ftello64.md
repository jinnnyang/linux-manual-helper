---
title: "rfio_ftello64(3): tells position in stream - Linux man page"
source: "https://linux.die.net/man/3/rfio_ftello64"
---

# rfio_ftello64(3) - Linux man page

## Name

rfio_ftell - tells the position in a stream

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "rfio_api.h"**

**long rfio_ftell (FILE *** *fp* **);**

Under Linux, for large files:  
**#define _LARGEFILE64_SOURCE**  
**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "rfio_api.h"**

**off64_t rfio_ftello64 (FILE *** *fp* **);**

For large files, under other systems:  
**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "rfio_api.h"**

**off64_t rfio_ftello64 (FILE *** *fp* **);**

## Description

**rfio_ftell** returns the current position in the file stream pointed by *fp* .

## Return Value

This routine returns the position if the operation was successful or -1 if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**EBADF**
: *fp* is not a valid descriptor.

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