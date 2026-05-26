---
title: zzip_file_real(3) - Linux man page
source: "https://linux.die.net/man/3/zzip_file_real"
---

# zzip_file_real(3) - Linux man page

## Name

zzip_file_real, zzip_dir_real, zzip_realdir, zzip_realfd - ...

## Synopsis

```
#include <zzip/lib.h>
```

**int zzip_file_real((ZZIP_FILE * fp));**
**int zzip_dir_real((ZZIP_DIR * dir));**
**void * zzip_realdir((ZZIP_DIR * dir));**
**int zzip_realfd((ZZIP_FILE * fp));**

## Description

The **zzip_dir_real** function checks if the ZZIP_DIR-handle is wrapping a real directory or a zip-archive. Returns 1 for a stat'able directory, and 0 for a handle to zip-archive.

The **zzip_realdir** function returns the posix DIR* handle (if one exists). Check before with **zzip_dir_real** if the the ZZIP_DIR points to a real directory.

The **zzip_realfd** function returns the posix file descriptor (if one exists). Check before with **zzip_file_real** if the the ZZIP_FILE points to a real file.

## Author

• Guido Draheim <[guidod@gmx.de](mailto:guidod@gmx.de)>

## Copyright

Copyright © 2000,2001,2002,2003 Guido Draheim All rights reserved, use under the restrictions of the Lesser GNU General Public License or alternatively the restrictions of the Mozilla Public License 1.1