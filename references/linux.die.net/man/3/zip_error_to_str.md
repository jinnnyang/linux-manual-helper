---
title: zip_error_to_str(3) - Linux man page
source: "https://linux.die.net/man/3/zip_error_to_str"
---

# zip_error_to_str(3) - Linux man page

## Name

zip_error_to_str - get string representation of zip error

## Library

libzip (-lzip)

## Synopsis

#include <zip.h>

int zip_error_to_str(char *buf, int len, int ze, int se);

## Description

The zip_error_to_str function stores a string describing the libzip error code **ze** in the user-provided buffer **buf** which has size **len.** The buffer is always NUL-terminated. **se** should be the value of the global variable **errno** at the time of the error or the zlib error code, depending on **ze.**

zip_error_to_str is especially useful if zip_open failed, since then there is no is available to store the error code; otherwise zip_strerror or zip_file_strerror are more convenient.

## Return Values

zip_error_to_str returns the number of characters that would have been written to a sufficiently sized **buf,** excluding the terminating NUL character.

## See Also

**[libzip](https://linux.die.net/man/3/libzip)** (3), **[zip_error_get](https://linux.die.net/man/3/zip_error_get)** (3), **[zip_error_get_sys_type](https://linux.die.net/man/3/zip_error_get_sys_type)** (3), **[zip_file_error_get](https://linux.die.net/man/3/zip_file_error_get)** (3), **[zip_file_strerror](https://linux.die.net/man/3/zip_file_strerror)** (3), **[zip_open](https://linux.die.net/man/3/zip_open)** (3), **[zip_strerror](https://linux.die.net/man/3/zip_strerror)** (3)

## Authors

Dieter Baron <[dillo@giga.or.at](mailto:dillo@giga.or.at)> and Thomas Klausner <[tk@giga.or.at](mailto:tk@giga.or.at)>