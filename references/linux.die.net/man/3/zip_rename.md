---
title: "zip_rename(3): rename file in zip archive - Linux man page"
source: "https://linux.die.net/man/3/zip_rename"
---

# zip_rename(3) - Linux man page

## Name

zip_rename - rename file in zip archive

## Library

libzip (-lzip)

## Synopsis

#include <zip.h>

int zip_rename(struct zip *archive, int index, const char *name);

## Description

The file at position **index** in the zip archive **archive** is renamed to **name.**

## Return Values

Upon successful completion 0 is returned. Otherwise, -1 is returned and the error code in **archive** is set to indicate the error.

## Errors

zip_rename fails if:

> [ZIP_ER_DELETED]
> : The file to be renamed has been deleted from the archive.
> 
> [ZIP_ER_EXISTS]
> : There is already a file called **name** in the archive.
> 
> [ZIP_ER_INVAL]
> : **index** is not a valid file index in **archive, name is NULL** or the empty string. Also a file cannot be renamed to a directory or vice versa. Directories are denoted by a trailing slash.

## See Also

***[libzip](https://linux.die.net/man/3/libzip)** (3)* , ***[zip_unchange](https://linux.die.net/man/3/zip_unchange)** (3)*

## Authors

Dieter Baron <[dillo@giga.or.at](mailto:dillo@giga.or.at)> and Thomas Klausner <[tk@giga.or.at](mailto:tk@giga.or.at)>