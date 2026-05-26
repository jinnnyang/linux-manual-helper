---
title: zip_strerror(3) - Linux man page
source: "https://linux.die.net/man/3/zip_strerror"
---

# zip_strerror(3) - Linux man page

## Name

zip_file_strerror , - .Nm zip_strerror get string representation for a zip error

## Library

libzip (-lzip)

## Synopsis

#include <zip.h>

const char * zip_file_strerror(struct zip_file *file);

const char * zip_strerror(struct zip *archive);

## Description

The zip_strerror function returns a string describing the last error for the zip archive **archive,** while the zip_file_strerror function does the same for a zip file **file** (one file in an archive). The returned string must not be modified or freed, and becomes invalid when **archive** or **file,** respectively, is closed or on the next call to zip_strerror or zip_file_strerror, respectively, for the same archive.

## Return Values

zip_file_strerror and zip_strerror return a pointer to the error string.

## See Also

***[libzip](https://linux.die.net/man/3/libzip)** (3)* , ***[zip_error_to_str](https://linux.die.net/man/3/zip_error_to_str)** (3)*

## Authors

Dieter Baron <[dillo@giga.or.at](mailto:dillo@giga.or.at)> and Thomas Klausner <[tk@giga.or.at](mailto:tk@giga.or.at)>

## Referenced By

**[zip_close](https://linux.die.net/man/3/zip_close)** (3)