---
title: "zip_errors(3): all libzip error codes - Linux man page"
source: "https://linux.die.net/man/3/zip_errors"
---

# zip_errors(3) - Linux man page

## Name

zip_errors - list of all libzip error codes

## Library

libzip (-lzip)

## Synopsis

#include <zip.h>

## Description

The following error codes are used by libzip:

> [ZIP_ER_OK]
> : No error.
> 
> [ZIP_ER_MULTIDISK]
> : Multi-disk zip archives not supported.
> 
> [ZIP_ER_RENAME]
> : Renaming temporary file failed.
> 
> [ZIP_ER_CLOSE]
> : Closing zip archive failed.
> 
> [ZIP_ER_SEEK]
> : Seek error.
> 
> [ZIP_ER_READ]
> : Read error.
> 
> [ZIP_ER_WRITE]
> : Write error.
> 
> [ZIP_ER_CRC]
> : CRC error.
> 
> [ZIP_ER_ZIPCLOSED]
> : Containing zip archive was closed.
> 
> [ZIP_ER_NOENT]
> : No such file.
> 
> [ZIP_ER_EXISTS]
> : File already exists.
> 
> [ZIP_ER_OPEN]
> : Can't open file.
> 
> [ZIP_ER_TMPOPEN]
> : Failure to create temporary file.
> 
> [ZIP_ER_ZLIB]
> : Zlib error.
> 
> [ZIP_ER_MEMORY]
> : Malloc failure.
> 
> [ZIP_ER_CHANGED]
> : Entry has been changed.
> 
> [ZIP_ER_COMPNOTSUPP]
> : Compression method not supported.
> 
> [ZIP_ER_EOF]
> : Premature EOF.
> 
> [ZIP_ER_INVAL]
> : Invalid argument.
> 
> [ZIP_ER_NOZIP]
> : Not a zip archive.
> 
> [ZIP_ER_INTERNAL]
> : Internal error.
> 
> [ZIP_ER_INCONS]
> : Zip archive inconsistent.
> 
> [ZIP_ER_REMOVE]
> : Can't remove file.
> 
> [ZIP_ER_DELETED]
> : Entry has been deleted.

## Authors

Dieter Baron <[dillo@giga.or.at](mailto:dillo@giga.or.at)> and Thomas Klausner <[tk@giga.or.at](mailto:tk@giga.or.at)>

## Referenced By

**[libzip](https://linux.die.net/man/3/libzip)** (3), **[zip_source_function](https://linux.die.net/man/3/zip_source_function)** (3)