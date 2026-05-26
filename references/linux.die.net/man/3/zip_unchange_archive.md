---
title: zip_unchange_archive(3) - Linux man page
source: "https://linux.die.net/man/3/zip_unchange_archive"
---

# zip_unchange_archive(3) - Linux man page

## Name

zip_unchange_archive - undo global changes to zip archive

## Library

libzip (-lzip)

## Synopsis

#include <zip.h>

int zip_unchange_archive(struct zip *archive);

## Description

Revert all global changes to the archive **archive.** This reverts changes to the archive comment and global flags.

## Return Values

Upon successful completion 0 is returned. Otherwise, -1 is returned and the error code in **archive** is set to indicate the error.

## See Also

***[libzip](https://linux.die.net/man/3/libzip)** (3)* , ***[zip_unchange](https://linux.die.net/man/3/zip_unchange)** (3)* , ***[zip_unchange_all](https://linux.die.net/man/3/zip_unchange_all)** (3)*

## Authors

Dieter Baron <[dillo@giga.or.at](mailto:dillo@giga.or.at)> and Thomas Klausner <[tk@giga.or.at](mailto:tk@giga.or.at)>