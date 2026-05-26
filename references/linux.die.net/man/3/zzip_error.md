---
title: zzip_error(3) - Linux man page
source: "https://linux.die.net/man/3/zzip_error"
---

# zzip_error(3) - Linux man page

## Name

zzip_error, zzip_seterror - ...

## Synopsis

```
#include <zzip/lib.h>
```

**int zzip_error((ZZIP_DIR * dir));**
**void zzip_seterror((ZZIP_DIR * dir, int errcode));**

## Description

The **zzip_seterror** function just does dir->errcode = errcode

## Author

• Guido Draheim <[guidod@gmx.de](mailto:guidod@gmx.de)>

## Copyright

Copyright © 2000,2001,2002,2003 Guido Draheim All rights reserved, use under the restrictions of the Lesser GNU General Public License or alternatively the restrictions of the Mozilla Public License 1.1