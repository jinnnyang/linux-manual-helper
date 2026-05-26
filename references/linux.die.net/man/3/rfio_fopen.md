---
title: "rfio_fopen(3): opens file - Linux man page"
source: "https://linux.die.net/man/3/rfio_fopen"
---

# rfio_fopen(3) - Linux man page

## Name

rfio_fopen - opens a file

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "rfio_api.h"**

**FILE *rfio_fopen (char *** *path* **, char *** *mode* **);**

Under Linux, for large files:  
**#define _LARGEFILE64_SOURCE**  
**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "rfio_api.h"**

**FILE *rfio_fopen64 (char *** *path* **, char** **mode* **);**

For large files, under other systems:  
**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "rfio_api.h"**

**FILE *rfio_fopen64 (char *** *path* **, char** **mode* **);**

## Description

**rfio_fopen** opens the file whose name is the string pointed to by **path** , a character string containing the filename specification, and associates a FILE stream with it.

**mode** is an access mode indicator. One of the characters "r" or "w".

**rfio_fopen64** allows to open large files (see NOTES).

## Return Value

This routine returns NULL if the operation failed or a non-NULL pointer to a FILE structure if the operation was successful. If it fails, **serrno** variable is set appropriately.

## Errors

**ENOENT**
: The named file/directory does not exist or is a null pathname.

**EACCES**
: Search permission is denied on a component of the *path* prefix.

**EFAULT**
: path is NULL

**ENOTDIR**
: A component of *path* prefix is not a directory.

**EINVAL**
: The mode provided to local open is invalid (see ***[fopen](https://linux.die.net/man/3/fopen)** (3)* )

**EMFILE**
: Too many open files

**ECONNRESET**
: Connection reset by peer

**ETIMEDOUT**
: Connection timed out

**ECONNREFUSED**
: Connection refused

**EHOSTUNREACH**
: No route to host

**SENOSHOST**
: Host unknown.

**SENOSSERV**
: Service unknown.

**SEBADVERSION**
: Version ID mismatch

**SECOMERR**
: Communication error.

**SERTYEXHAUST**
: Retry count exhausted

**SENORCODE**
: Host did not return error number

**SEHOSTREFUSED**
: Host is not on local network and no mapping found

## Notes

On Irix, Tru64 and IA64 the 64 bit mode is the default one, rfio_fopen and rfio_fopen64 are identical.

## See Also

*****[fopen](https://linux.die.net/man/3/fopen)** (3)*** , *****[rfio_serror](https://linux.die.net/man/3/rfio_serror)** (3)*** , *****[rfio_perror](https://linux.die.net/man/3/rfio_perror)** (3)*** , *****[serrno](https://linux.die.net/man/3/serrno)** (3)***

## Author

**LCG Grid Deployment** Team

## Referenced By

**[rfio_fclose](https://linux.die.net/man/3/rfio_fclose)** (3), **[rfio_ferror](https://linux.die.net/man/3/rfio_ferror)** (3), **[rfio_fflush](https://linux.die.net/man/3/rfio_fflush)** (3), **[rfio_fileno](https://linux.die.net/man/3/rfio_fileno)** (3), **[rfio_fread](https://linux.die.net/man/3/rfio_fread)** (3), **[rfio_fseeko64](https://linux.die.net/man/3/rfio_fseeko64)** (3), **[rfio_ftello64](https://linux.die.net/man/3/rfio_ftello64)** (3), **[rfio_fwrite](https://linux.die.net/man/3/rfio_fwrite)** (3)