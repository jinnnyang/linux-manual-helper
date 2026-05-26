---
title: zzip_seek32(3) - Linux man page
source: "https://linux.die.net/man/3/zzip_seek32"
---

# zzip_seek32(3) - Linux man page

## Name

zzip_seek, zzip_seek32 - ...

## Synopsis

```
#include <zzip/lib.h>
```

**zzip_off_t zzip_seek((ZZIP_FILE * fp, zzip_off_t offset, int whence));**
**long zzip_seek32((ZZIP_FILE * fp, long offset, int whence));**

## Description

The **zzip_seek32** function is provided for users who can not use any largefile-mode.

## Author

• Guido Draheim <[guidod@gmx.de](mailto:guidod@gmx.de)> Tomi Ollila <[Tomi.Ollila@iki.fi](mailto:Tomi.Ollila@iki.fi)>

## Copyright

Copyright © 1999,2000,2001,2002,2003 Guido Draheim All rights reserved, use under the restrictions of the Lesser GNU General Public License or alternatively the restrictions of the Mozilla Public License 1.1