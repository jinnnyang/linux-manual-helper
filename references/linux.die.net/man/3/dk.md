---
title: "dk(3): Include file - Linux man page"
source: "https://linux.die.net/man/3/dk"
---

# dk(3) - Linux man page

## Name

dk.h - Include file

## Description

The dk.h is the first file a dklibs-based application includes.

Some other files are included from here:

• dkconfig.h
The dkconfig.h file includes the "config.h" file provided by the configure script during installation. If this script was not run dkconfd.h containing a default configuration is inluded instead.

The dkconftr.h file is included next, HAVE_ ... definitions are converted into DK_HAVE_ ... definitions.

During installation (make install) a new version of the dkconfig.h file is created to fix the DK_HAVE_ ... settings.
• dkproto.h
This file defines the *DK_PR ()* , *DK_P1 ()* , *DK_P2 ()* ... macros allowing to use both compiler requiring ANSI-C prototypes or K&R function declarations.
• dktypes.h
contains the type definitions for data types used by the libraries.

Data types are explained in the man page of functions using these data types.

## Author

Dirk Krause

## Copyright And License

Copyright © 2001-2005, Dirk Krause All rights reserved.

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

**[dkport](https://linux.die.net/man/3/dkport)** (3)