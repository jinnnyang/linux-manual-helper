---
title: "zip_source_free(3): free zip data source - Linux man page"
source: "https://linux.die.net/man/3/zip_source_free"
---

# zip_source_free(3) - Linux man page

## Name

zip_source_free - free zip data source

## Library

libzip (-lzip)

## Synopsis

#include <zip.h>

void zip_source_free(struct zip_source *source);

## Description

The function zip_source_free frees the zip data source **source.** If **source** is **NULL,** it does nothing.

*NOTE* : This function should not be called on a **source** after it was used successfully in a ***[zip_add](https://linux.die.net/man/3/zip_add)** (3)* or ***[zip_replace](https://linux.die.net/man/3/zip_replace)** (3)* call.

## See Also

***[libzip](https://linux.die.net/man/3/libzip)** (3)* , ***[zip_source_buffer](https://linux.die.net/man/3/zip_source_buffer)** (3)* , ***[zip_source_file](https://linux.die.net/man/3/zip_source_file)** (3)* , ***[zip_source_filep](https://linux.die.net/man/3/zip_source_filep)** (3)* , ***[zip_source_function](https://linux.die.net/man/3/zip_source_function)** (3)* , ***[zip_source_zip](https://linux.die.net/man/3/zip_source_zip)** (3)*

## Authors

Dieter Baron <[dillo@giga.or.at](mailto:dillo@giga.or.at)> and Thomas Klausner <[tk@giga.or.at](mailto:tk@giga.or.at)>