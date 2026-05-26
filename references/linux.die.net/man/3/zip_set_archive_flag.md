---
title: "zip_set_archive_flag(3): set zip archive flag - Linux man page"
source: "https://linux.die.net/man/3/zip_set_archive_flag"
---

# zip_set_archive_flag(3) - Linux man page

## Name

zip_set_archive_flag - set zip archive flag

## Library

libzip (-lzip)

## Synopsis

#include <zip.h>

int zip_set_archive_flag(struct zip *archive, int flag, int value);

## Description

The zip_set_archive_flag function sets the flag **flag** for the archive **archive** to the value **value.**

Supported flags are:

> **ZIP_AFL_TORRENT**
> : Create a torrent-zipped archive. This restricts the values that can be set from the application side. In particular, time stamps are not saved and the order of the files in the archive is alphabetical. No file comments or extended attributes are allowed and the archive comment can not be chosen.

## Return Values

Upon successful completion 0 is returned, and -1 if an error occurred.

## See Also

***[libzip](https://linux.die.net/man/3/libzip)** (3)* , ***[zip_get_archive_flag](https://linux.die.net/man/3/zip_get_archive_flag)** (3)*

## Authors

Dieter Baron <[dillo@giga.or.at](mailto:dillo@giga.or.at)> and Thomas Klausner <[tk@giga.or.at](mailto:tk@giga.or.at)>

## Referenced By

**[ziptorrent](https://linux.die.net/man/1/ziptorrent)** (1)