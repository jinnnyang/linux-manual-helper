---
title: "ksort(1): Krause's sort clone - Linux man page"
source: "https://linux.die.net/man/1/ksort"
---

# ksort(1) - Linux man page

## Name

ksort - Krause's sort clone

## Synopsis

ksort **options** ***file** (s)*

## Description

This program sorts input linewise and writes the result to standard output or a name specified in the *option* . It is mainly intended for users on operating systems shipped without a "native" sort program.

## Options

**-o** *output-file*

: redirects output to the specified file.

**-b**

ignores leading blanks.

**-n**

not case-sensitive.

**-d**

sorts by decimal numbers at the beginning of lines.

**-f**

sorts by floating point numbers (in C notation) at the beginning of lines.

**-i**

inverts the sort order.

**-m**

merges duplicated lines.
**-c** *options*
: saves the *option* as permanent options.

**-r** ...
: ignores the permanent options for one program invokation.

**-u**

removes the permanent options.

## Return Value

The program returns exit code 0 on success, a positive exit code on errors.

## See Also

[http://dktools.sourceforge.net/ksort.html](http://dktools.sourceforge.net/ksort.html)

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

## Last Modification

2005/03/22