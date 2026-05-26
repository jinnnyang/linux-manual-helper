---
title: "zip_stat_init(3): initialize zip_stat structure - Linux man page"
source: "https://linux.die.net/man/3/zip_stat_init"
---

# zip_stat_init(3) - Linux man page

## Name

zip_stat_init - initialize zip_stat structure

## Library

libzip (-lzip)

## Synopsis

#include <zip.h>

void zip_stat_init(struct zip_stat *sb);

## Description

The zip_stat_init function initializes the members of a struct zip_stat. The current members are described in ***[zip_stat](https://linux.die.net/man/3/zip_stat)** (3)* , but this function should be used to initialize it to make sure none are missed.

## Return Values

If **sb** is valid, the function is always successful.

## See Also

***[libzip](https://linux.die.net/man/3/libzip)** (3)* , ***[zip_stat](https://linux.die.net/man/3/zip_stat)** (3)*

## Authors

Dieter Baron <[dillo@giga.or.at](mailto:dillo@giga.or.at)> and Thomas Klausner <[tk@giga.or.at](mailto:tk@giga.or.at)>

## Referenced By

**[zip_source_function](https://linux.die.net/man/3/zip_source_function)** (3)