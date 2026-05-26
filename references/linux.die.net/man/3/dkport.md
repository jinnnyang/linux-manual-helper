---
title: "dkport(3): portability layer - Linux man page"
source: "https://linux.die.net/man/3/dkport"
---

# dkport(3) - Linux man page

## Name

dkport - portability layer

## Description

This library is a portability layer, hiding system differences from the application programmer.

The following headers/modules are contained:

• dk
includes some other include files to configure the library.
• dkmem
contains functions and macros for dynamic memory allocation.
• dksignal
implements portable signal handling.
• dkss (obsoleted)
searches for strings.
• dklog (obsoleted)
contains functions for logging.
• dkenc
provides functions for encoding changes.
• dkstr
contains various functions for string handling.
• dkstrdc
deletes comments at the end of configuration file lines.
• dksf
is an interface to various system functions, i.e. information about files, directory traversal...
• dkma
provides mathematical operations with additional checks to prevent range overflow or 0 division.
• dkslsupp
converts syslog keystring (i.e. "auth.notice") into the appropriate numeric values.

## See Also

**[dk](https://linux.die.net/man/3/dk)** (3), **[dkmem](https://linux.die.net/man/3/dkmem)** (3), **[dksignal](https://linux.die.net/man/3/dksignal)** (3), **dkpstr** (3), **dkss** (3), **dklog** (3), **[dkenc](https://linux.die.net/man/3/dkenc)** (3), **[dkstr](https://linux.die.net/man/3/dkstr)** (3), **dkstrdc** (3), **[dksf](https://linux.die.net/man/3/dksf)** (3), **[dkma](https://linux.die.net/man/3/dkma)** (3) and **[dkslsupp](https://linux.die.net/man/3/dkslsupp)** (3)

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

## Referenced By

**[dklibs](https://linux.die.net/man/3/dklibs)** (3)