---
title: zzip_dirhandle(3) - Linux man page
source: "https://linux.die.net/man/3/zzip_dirhandle"
---

# zzip_dirhandle(3) - Linux man page

## Name

zzip_dirhandle, zzip_dirfd - ...

## Synopsis

```
#include <zzip/lib.h>
```

**ZZIP_DIR * zzip_dirhandle((ZZIP_FILE * fp));**
**int zzip_dirfd((ZZIP_DIR * dir));**

## Description

The **zzip_dirfd** function will just return dir->fd

If a ZZIP_DIR does point to a zipfile then the file-descriptor of that zipfile is returned, otherwise a NULL is returned and the ZZIP_DIR wraps a real directory DIR (if you have dirent on your system).

## Author

• Guido Draheim <[guidod@gmx.de](mailto:guidod@gmx.de)>

## Copyright

Copyright © 2000,2001,2002,2003 Guido Draheim All rights reserved, use under the restrictions of the Lesser GNU General Public License or alternatively the restrictions of the Mozilla Public License 1.1