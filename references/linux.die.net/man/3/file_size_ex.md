---
title: file_size_ex(3) - Linux man page
source: "https://linux.die.net/man/3/file_size_ex"
---

# file_size_ex(3) - Linux man page

## Name

file_size_ex - Returns the size of a file in bytes. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**uint64_t file_size_ex(const char *filename);**

## Description

Returns the size of a file, in bytes. If the file does not exist or an error occurs, it will return zero and store the system error code in errno.

## See Also

***[file_exists](https://linux.die.net/man/3/file_exists)** (3)* , ***[file_time](https://linux.die.net/man/3/file_time)** (3)* , ***[expackf](https://linux.die.net/man/3/expackf)** (3)*

## Referenced By

**[exists](https://linux.die.net/man/3/exists)** (3)