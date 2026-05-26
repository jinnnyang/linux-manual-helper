---
title: zzip_telldir32(3) - Linux man page
source: "https://linux.die.net/man/3/zzip_telldir32"
---

# zzip_telldir32(3) - Linux man page

## Name

zzip_rewinddir, zzip_telldir, zzip_seekdir, zzip_telldir32, zzip_seekdir32 -

## Synopsis

```
#include <zzip/lib.h>
```

**void zzip_rewinddir((ZZIP_DIR * dir));**
**zzip_off_t zzip_telldir((ZZIP_DIR * dir));**
**void zzip_seekdir((ZZIP_DIR * dir, zzip_off_t offset));**
**long zzip_telldir32((ZZIP_DIR * dir));**
**void zzip_seekdir32((ZZIP_DIR * dir, long offset));**

## Description

The **zzip_rewinddir** function is the equivalent of a ****rewinddir** (2)** for a realdir or the zipfile in place of a directory. The ZZIP_DIR handle returned from **zzip_opendir** has a flag saying realdir or zipfile. As for a zipfile, the filenames will include the filesubpath, so take care.

The **zzip_telldir** function is the equivalent of ****telldir** (2)** for a realdir or zipfile.

The **zzip_seekdir** function is the equivalent of ****seekdir** (2)** for a realdir or zipfile.

The **zzip_telldir32** function is provided for users who can not use any largefile-mode.

The **zzip_seekdir32** function is provided for users who can not use any largefile-mode.

## Author

• Guido Draheim <[guidod@gmx.de](mailto:guidod@gmx.de)>

## Copyright

Copyright © 1999,2000,2001,2002,2003 Guido Draheim All rights reserved, use under the restrictions of the Lesser GNU General Public License or alternatively the restrictions of the Mozilla Public License 1.1