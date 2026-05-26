---
title: "zip_error_get_sys_type(3): system error code - Linux man page"
source: "https://linux.die.net/man/3/zip_error_get_sys_type"
---

# zip_error_get_sys_type(3) - Linux man page

## Name

zip_error_get_sys_type - get type of system error code

## Library

libzip (-lzip)

## Synopsis

#include <zip.h>

int zip_error_get_sys_type(int ze);

## Description

The zip_error_get_sys_type function returns the type of the system error code for the libzip error **ze.** Possible types are:

> **ZIP_ET_NONE**
> : System error code is unused.
> 
> **ZIP_ET_SYS**
> : System error code is an errno value.
> 
> **ZIP_ET_ZLIB**
> : System error code is from ***[zlib](https://linux.die.net/man/3/zlib)** (3)* .

## See Also

***[libzip](https://linux.die.net/man/3/libzip)** (3)* , ***[zip_error_get](https://linux.die.net/man/3/zip_error_get)** (3)* , ***[zip_error_to_str](https://linux.die.net/man/3/zip_error_to_str)** (3)* , ***[zip_file_error_get](https://linux.die.net/man/3/zip_file_error_get)** (3)*

## Authors

Dieter Baron <[dillo@giga.or.at](mailto:dillo@giga.or.at)> and Thomas Klausner <[tk@giga.or.at](mailto:tk@giga.or.at)>