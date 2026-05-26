---
title: "addctrld(1): add CTRL-d - Linux man page"
source: "https://linux.die.net/man/1/addctrld"
---

# addctrld(1) - Linux man page

## Name

addctrld - add a CTRL-d

## Synopsis

addctrld

## Description

The program runs as a filter, standard input is passed to standard output, a CTRL-d is appended. Some PS print jobs generated on UNIX systems contain pure PostScript without a finishing CTRL-d. Sending such a print job to a printer may cause problems as the end of print job is not recognized properly by the printer.

## Notes

Modern print systems -- i.e. LPRng -- provide print filters like ifhp to add PJL headers and trailers for various printer models. This is a much better idea than addctrld's approach to simply add a CTRL-d.

Use the addctrld program only when copying PS print jobs directly to LPT1: on Windows systems.

## Return Value

The program returns exit code 0 on success, a positive value on errors.

## See Also

[http://dktools.sourceforge.net/addctrld.html](http://dktools.sourceforge.net/addctrld.html)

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

2004/07/06