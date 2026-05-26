---
title: zip_error_get(3) - Linux man page
source: "https://linux.die.net/man/3/zip_error_get"
---

# zip_error_get(3) - Linux man page

## Name

zip_error_get , - .Nm zip_file_error_get get error codes for archive or file

## Library

libzip (-lzip)

## Synopsis

#include <zip.h>

void zip_error_get(struct zip *archive, int *zep, int *sep);

void zip_file_error_get(struct zip_file *file, int *zep, int *sep);

## Description

The zip_error_get function returns the error codes for the zip archive **archive.** If **zep** is not **NULL, *zep** will be filled in with the error code from libzip. Similarly, ***sep** will contain the corresponding system error code, if **sep** is not **NULL;** use zip_error_get_sys_type to determine the type of system error code.

The zip_file_error_get function does the same for the zip file **file.**

## See Also

***[libzip](https://linux.die.net/man/3/libzip)** (3)* , ***[zip_error_clear](https://linux.die.net/man/3/zip_error_clear)** (3)* , ***[zip_error_get_sys_type](https://linux.die.net/man/3/zip_error_get_sys_type)** (3)* , ***[zip_error_to_str](https://linux.die.net/man/3/zip_error_to_str)** (3)*

## Authors

Dieter Baron <[dillo@giga.or.at](mailto:dillo@giga.or.at)> and Thomas Klausner <[tk@giga.or.at](mailto:tk@giga.or.at)>

## Referenced By

**[zip_close](https://linux.die.net/man/3/zip_close)** (3)