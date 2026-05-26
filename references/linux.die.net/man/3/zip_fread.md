---
title: "zip_fread(3): read from file - Linux man page"
source: "https://linux.die.net/man/3/zip_fread"
---

# zip_fread(3) - Linux man page

## Name

zip_fread - read from file

## Library

libzip (-lzip)

## Synopsis

#include <zip.h>

int zip_fread(struct zip_file *file, void *buf, int nbytes);

## Description

The zip_fread function reads at most **nbytes** bytes from **file** into **buf.**

## Return Values

If successful, the number of bytes actually read is returned. Otherwise, -1 is returned.

## See Also

***[libzip](https://linux.die.net/man/3/libzip)** (3)* , ***[zip_fclose](https://linux.die.net/man/3/zip_fclose)** (3)* , ***[zip_fopen](https://linux.die.net/man/3/zip_fopen)** (3)*

## Authors

Dieter Baron <[dillo@giga.or.at](mailto:dillo@giga.or.at)> and Thomas Klausner <[tk@giga.or.at](mailto:tk@giga.or.at)>