---
title: "zip_add_dir(3): add directory to zip archive - Linux man page"
source: "https://linux.die.net/man/3/zip_add_dir"
---

# zip_add_dir(3) - Linux man page

## Name

zip_add_dir - add directory to zip archive

## Library

libzip (-lzip)

## Synopsis

#include <zip.h>

int zip_add_dir(struct zip *archive, const char *name);

## Description

The function zip_add_dir adds a directory to a zip archive. The argument **archive** specifies the zip archive to which the directory should be added. **name** is the directory's name in the zip archive.

## Return Values

Upon successful completion, the index of the new entry in the archive is returned. Otherwise, -1 is returned and the error code in **archive** is set to indicate the error.

## Errors

zip_add_dir fails if:

> [ZIP_ER_EXISTS]
> : There is already an entry called **name** in the archive.
> 
> [ZIP_ER_INVAL]
> : **archive** or **name** are **NULL.**
> 
> [ZIP_ER_MEMORY]
> : Required memory could not be allocated.

## See Also

***[libzip](https://linux.die.net/man/3/libzip)** (3)* , ***[zip_add](https://linux.die.net/man/3/zip_add)** (3)*

## Authors

Dieter Baron <[dillo@giga.or.at](mailto:dillo@giga.or.at)> and Thomas Klausner <[tk@giga.or.at](mailto:tk@giga.or.at)>