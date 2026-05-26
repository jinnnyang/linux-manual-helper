---
title: rfio_readdir(3) - Linux man page
source: "https://linux.die.net/man/3/rfio_readdir"
---

# rfio_readdir(3) - Linux man page

## Name

rfio_readdir - read directory opened by **rfio_opendir**

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include <[dirent.h](https://linux.die.net/include/dirent.h)>**  
**#include "rfio_api.h"**

**struct dirent *rfio_readdir (RDIR *** *dirp* **);**

## Description

**rfio_readdir** reads the directory opened by **rfio_opendir** . This routine returns a pointer to a structure containing the current directory entry.

*dirp*
: specifies the pointer value returned by **rfio_opendir** .

## Notes

Only the fields d_name, d_reclen and on some platforms d_namlen are filled. For LCG directories, a multi-threaded application will need to initialize itself the Cthread (LCG Thread Interface) library ; this is done by including "shift/Cthread_api.h" and calling the function Cthread_init() at the beginning. Otherwise accessing LCG directories will not be thread-safe. See ***[cthread](https://linux.die.net/man/3/cthread)** (3)* .

## Return Value

This routine returns a pointer to a structure containing the current directory entry if the operation was successful or NULL if the end of the directory was reached or if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**EBADF**
: File descriptor in DIR structure is invalid.

**EFAULT**
: *dirp* is a NULL pointer.

**SENOSHOST**
: Host unknown.

**SENOSSERV**
: Service unknown.

**SECOMERR**
: Communication error.

## See Also

*****[rfio_closedir](https://linux.die.net/man/3/rfio_closedir)** (3)*** , *****[rfio_opendir](https://linux.die.net/man/3/rfio_opendir)** (3)*** , *****[rfio_rewinddir](https://linux.die.net/man/3/rfio_rewinddir)** (3)*** , **dirent**

## Author

**LCG Grid Deployment** Team