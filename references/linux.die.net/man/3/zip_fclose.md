---
title: "zip_fclose(3): close file in zip archive - Linux man page"
source: "https://linux.die.net/man/3/zip_fclose"
---

# zip_fclose(3) - Linux man page

## Name

zip_fclose - close file in zip archive

## Library

libzip (-lzip)

## Synopsis

#include <zip.h>

int zip_fclose(struct zip_file *file);

## Description

The zip_fclose function closes **file** and frees the memory allocated for it.

## Return Values

Upon successful completion 0 is returned. Otherwise, the error code is returned.

## See Also

***[libzip](https://linux.die.net/man/3/libzip)** (3)* , ***[zip_fopen](https://linux.die.net/man/3/zip_fopen)** (3)* , ***[zip_fread](https://linux.die.net/man/3/zip_fread)** (3)*

## Authors

Dieter Baron <[dillo@giga.or.at](mailto:dillo@giga.or.at)> and Thomas Klausner <[tk@giga.or.at](mailto:tk@giga.or.at)>