---
title: zzip_tell32(3) - Linux man page
source: "https://linux.die.net/man/3/zzip_tell32"
---

# zzip_tell32(3) - Linux man page

## Name

zzip_tell, zzip_tell32 - ...

## Synopsis

```
#include <zzip/lib.h>
```

**zzip_off_t zzip_tell((ZZIP_FILE * fp));**
**long zzip_tell32((ZZIP_FILE * fp));**

## Description

The **zzip_tell32** function is provided for users who can not use any largefile-mode.

## Author

• Guido Draheim <[guidod@gmx.de](mailto:guidod@gmx.de)> Tomi Ollila <[Tomi.Ollila@iki.fi](mailto:Tomi.Ollila@iki.fi)>

## Copyright

Copyright © 1999,2000,2001,2002,2003 Guido Draheim All rights reserved, use under the restrictions of the Lesser GNU General Public License or alternatively the restrictions of the Mozilla Public License 1.1