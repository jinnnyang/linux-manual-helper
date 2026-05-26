---
title: zip_error_clear(3) - Linux man page
source: "https://linux.die.net/man/3/zip_error_clear"
---

# zip_error_clear(3) - Linux man page

## Name

zip_error_clear , - .Nm zip_file_error_clear clear error state for archive or file

## Library

libzip (-lzip)

## Synopsis

#include <zip.h>

void zip_error_clear(struct zip *archive);

void zip_file_error_clear(struct zip_file *file);

## Description

The zip_error_clear function clears the error state for the zip archive **archive.**

The zip_file_error_clear function does the same for the zip file **file.**

## See Also

***[libzip](https://linux.die.net/man/3/libzip)** (3)* , ***[zip_error_get](https://linux.die.net/man/3/zip_error_get)** (3)*

## Authors

Dieter Baron <[dillo@giga.or.at](mailto:dillo@giga.or.at)> and Thomas Klausner <[tk@giga.or.at](mailto:tk@giga.or.at)>

## Referenced By

**[zip_file_error_get](https://linux.die.net/man/3/zip_file_error_get)** (3)