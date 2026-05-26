---
title: "dkstt(3): string tables - Linux man page"
source: "https://linux.die.net/man/3/dkstt"
---

# dkstt(3) - Linux man page

## Name

dkstt - string tables

## Synopsis

```
#include <dkstt.h>

dk_stt_t *
dkstt_open (dk_stream_t *st);

void
dkstt_close (dk_stt_t *s);

char *
dkstt_find (dk_stt_t *s, char *key, char *def);
```

## Description

String tables are binary key/value pair tables. They can be used to localize applications.

The *dkstt_open()* function creates a new string table and initializes it by reading data from the stream *st* . After usage a string table must be destroyed using the *dkstt_close()* function.

The *dkstt_find()* function searches in the string table for an entry matching the specified *key* . The value for this entry is returned. If there is no matching entry the default string *def* is returned.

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

**[stc](https://linux.die.net/man/1/stc)** (1)