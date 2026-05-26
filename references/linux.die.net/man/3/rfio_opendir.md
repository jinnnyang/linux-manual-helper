---
title: "rfio_opendir(3): open directory - Linux man page"
source: "https://linux.die.net/man/3/rfio_opendir"
---

# rfio_opendir(3) - Linux man page

## Name

rfio_opendir - open a directory

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "rfio_api.h"**

**RDIR *rfio_opendir (const char *** *path* **);**

## Description

**rfio_opendir** opens a directory to be used in subsequent **rfio_readdir** operations. A **RDIR** structure and a buffer to cache the directory entries are allocated in the client API.

*path*
: specifies the logical pathname relative to the current directory or the full pathname.

## Notes

For LCG directories, a multi-threaded application will need to initialize itself the Cthread (LCG Thread Interface) library ; this is done by including "shift/Cthread_api.h" and calling the function Cthread_init() at the beginning. Otherwise accessing LCG directories will not be thread-safe. See ***[cthread](https://linux.die.net/man/3/cthread)** (3)* .

## Return Value

This routine returns a pointer to be used in the subsequent directory function calls if the operation was successful or NULL if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**ENOENT**
: A component of *path* prefix does not exist or *path* is a null pathname.

**EACCES**
: Search permission is denied on a component of the *path* prefix or read permission is denied on *path* .

**EFAULT**
: *path* is a NULL pointer.

**ENOTDIR**
: A component of *path* prefix is not a directory.

**ENAMETOOLONG**
: The length of *path* exceeds **CA_MAXPATHLEN** or the length of a *path* component exceeds **CA_MAXNAMELEN** .

**SENOSHOST**
: Host unknown.

**SENOSSERV**
: Service unknown.

**SECOMERR**
: Communication error.

## See Also

*****[castor_limits](https://linux.die.net/man/4/castor_limits)** (4)*** , *****[rfio_closedir](https://linux.die.net/man/3/rfio_closedir)** (3)*** , *****[rfio_readdir](https://linux.die.net/man/3/rfio_readdir)** (3)*** , *****[rfio_rewinddir](https://linux.die.net/man/3/rfio_rewinddir)** (3)***

## Author

**LCG Grid Deployment** Team