---
title: "dklibs(3): Dirk Krause's library set - Linux man page"
source: "https://linux.die.net/man/3/dklibs"
---

# dklibs(3) - Linux man page

## Name

dklibs - Dirk Krause's library set

## Description

The dklibs package contains a set of libraries for various purposes:

• dkport
The dkport library provides a portability layer and hides system-specific code from the application developer.
• dkc
The dkc library contains modules for
+ unsorted and sorted data storage
+ generic I/O
+ application support, such as
: - string tables
: - file search
: - logging
: - preferences management

• dknet
The dknet library allows portable programming of TCP/IP networking on the client side.
• dktrace
The dktrace library is needed if the tracecc preprocessor is used to generate debug messages.
Additionally there are some tools to support developers:
• stc
A string table compiler to translate string table source texts into binary string tables.
• tracecc/trana
A preprocessor allowing to insert debug message output into source code and an analysis tool helping you to inspect debug output.

## See Also

**[dkport](https://linux.die.net/man/3/dkport)** (3), **dkc** (3), **dknet** (3), **dktrace** (3), **[stc](https://linux.die.net/man/1/stc)** (1), **[tracecc](https://linux.die.net/man/1/tracecc)** (1) and **[trana](https://linux.die.net/man/1/trana)** (1)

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