---
title: file_time(3) - Linux man page
source: "https://linux.die.net/man/3/file_time"
---

# file_time(3) - Linux man page

## Name

file_time - Returns the modification time of a file. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**time_t file_time(const char *filename);**

## Description

Returns the modification time (number of seconds since 00:00:00 GMT 1/1/1970) of a file. If the file does not exist or an error occurs, it will return zero and store the system error code in errno.

## See Also

***[file_exists](https://linux.die.net/man/3/file_exists)** (3)* , ***[file_size_ex](https://linux.die.net/man/3/file_size_ex)** (3)*

## Referenced By

**[exists](https://linux.die.net/man/3/exists)** (3)