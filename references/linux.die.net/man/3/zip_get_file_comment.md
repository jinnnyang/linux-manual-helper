---
title: zip_get_file_comment(3) - Linux man page
source: "https://linux.die.net/man/3/zip_get_file_comment"
---

# zip_get_file_comment(3) - Linux man page

## Name

zip_get_file_comment - get comment for file in zip

## Library

libzip (-lzip)

## Synopsis

#include <zip.h>

const char * zip_get_file_comment(struct zip *archive, int index, int *lenp, int flags);

## Description

The zip_get_file_comment function returns the comment for the file at position **index** in the zip archive. This pointer should not be modified or ***[free](https://linux.die.net/man/3/free)** (3)* Ap d. If **lenp** is not **NULL,** the integer to which it points will be set to the length of the comment. If **flags** is set to **ZIP_FL_UNCHANGED,** the original unchanged comment is returned.

## Return Values

Upon successful completion, a pointer to the comment is returned, or **NULL** if there is no comment. In case of an error, **NULL** is returned and the error code in **archive** is set to indicate the error.

## Errors

zip_get_file_comment fails if:

> [ZIP_ER_INVAL]
> : **index** is not a valid file index in **archive.**

## See Also

***[libzip](https://linux.die.net/man/3/libzip)** (3)* , ***[zip_get_archive_comment](https://linux.die.net/man/3/zip_get_archive_comment)** (3)*

## Authors

Dieter Baron <[dillo@giga.or.at](mailto:dillo@giga.or.at)> and Thomas Klausner <[tk@giga.or.at](mailto:tk@giga.or.at)>

## Referenced By

**[zip_set_archive_comment](https://linux.die.net/man/3/zip_set_archive_comment)** (3), **[zip_set_file_comment](https://linux.die.net/man/3/zip_set_file_comment)** (3)