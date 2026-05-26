---
title: zzip_opendir_ext_io(3) - Linux man page
source: "https://linux.die.net/man/3/zzip_opendir_ext_io"
---

# zzip_opendir_ext_io(3) - Linux man page

## Name

zzip_opendir, zzip_opendir_ext_io - ...

## Synopsis

```
#include <zzip/lib.h>
```

**ZZIP_DIR * zzip_opendir((zzip_char_t * filename));**
**ZZIP_DIR * zzip_opendir_ext_io((zzip_char_t * filename, int o_modes, zzip_strings_t * ext, zzip_plugin_io_t io));**

## Description

The **zzip_opendir_ext_io** function uses explicit ext and io instead of the internal defaults, setting them to zero is equivalent to **zzip_opendir**

## Author

• Guido Draheim <[guidod@gmx.de](mailto:guidod@gmx.de)>

## Copyright

Copyright © 1999,2000,2001,2002,2003 Guido Draheim All rights reserved, use under the restrictions of the Lesser GNU General Public License or alternatively the restrictions of the Mozilla Public License 1.1