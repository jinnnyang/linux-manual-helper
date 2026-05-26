---
title: "dksfc(3): constants for use with dksf functions - Linux man page"
source: "https://linux.die.net/man/3/dksfc"
---

# dksfc(3) - Linux man page

## Name

dksfc - constants for use with dksf functions.

## Synopsis

```
#include <dksfc.h>
```

## Description

The module defines contants for use with functions in the dksf module.

**File types**

• DK_FT_REG
indicates that a file type is "regular file".
• DK_FT_DIR
... directory.
• DK_FT_FIFO
... FIFO .
• DK_FT_CHR
... character special device.
• DK_FT_BLK
... block special device.
• DK_FT_SOCKET
... socket.
• DK_FT_OTHER
... any other file type (unknown to the dklibs library set).
• DK_FT_SYMLINK
... symbolic link. If a directory entry is a symbolic link the file type consists of an or-combination, i.e.
: 
  ```
  DK_FT_SYMLINK | DK_FT_REG
  ```

**Permissions to files and directories**

• DK_PERM_SUID
The SUID bit is set.
• DK_PERM_SGID
The SGID bit is set.
• DK_PERM_VTX
The VTX-bit (sticky-bit) is set.
• DK_PERM_U_READ , DK_PERM_U_WRITE , DK_PERM_U_EXECUTE
The user has read/write/execute permissions.
• DK_PERM_G_READ , DK_PERM_G_WRITE , DK_PERM_G_EXECUTE
...group...
• DK_PERM_O_READ , DK_PERM_O_WRITE , DK_PERM_O_EXECUTE
...other users...

## Author

Dirk Krause

## Copyright And License

Copyright © 2001-2008, Dirk Krause All rights reserved.

Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:

```
* Redistributions of source code must retain the above
  copyright notice, this list of conditions and the
  following disclaimer.

* Redistributions in binary form must reproduce the above
  copyright notice, this list of conditions and the following
  disclaimer in the documentation and/or other materials
  provided with the distribution.

* Neither the name of the Dirk Krause nor the names of
  contributors may be used to endorse or promote products
  derived from this software without specific prior written
  permission.
```

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS " AS IS " AND ANY EXPRESS OR IMPLIED WARRANTIES , INCLUDING , BUT NOT LIMITED TO , THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED . IN NO EVENT SHALL THE COPYRIGHT OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT , INDIRECT , INCIDENTAL , SPECIAL , EXEMPLARY , OR CONSEQUENTIAL DAMAGES ( INCLUDING , BUT NOT LIMITED TO , PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES ; LOSS OF USE , DATA , OR PROFITS ; OR BUSINESS INTERRUPTION ) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY , WHETHER IN CONTRACT , STRICT LIABILITY , OR TORT ( INCLUDING NEGLIGENCE OR OTHERWISE ) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE , EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE .