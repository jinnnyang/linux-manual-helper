---
title: "edbp(1): Erase disk bit patterns - Linux man page"
source: "https://linux.die.net/man/1/edbp"
---

# edbp(1) - Linux man page

## Name

edbp - Erase disk bit patterns

## Synopsis

```
edbp [<passno> [<blocksize>] ]
```

## Description

The edbp program produces an ''endless'' sequence of byte block containing a pattern to overwrite a disk. Typically you will pipe the output of edbp into a dd command to overwrite a disk.

## Return Value

The program returns exit status 0 on success, any other exit status indicates an error.

## Examples

```
for i in 7 6 5 4 3 2 1 0
do
  edbp $i | dd of=/dev/sda
done
```

overwrites a hard disk 8 times using different bytes. The final ''edbp 0'' produces 0x00 bytes, so any OS installation routine will detect /dev/sda as new (empty as shipped after production) disk. =head1

ENVIRONMENT

## Author

Dirk Krause

## Copyright And License

Copyright © 2010, Dirk Krause All rights reserved.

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

## See Also

**[rndbytes](https://linux.die.net/man/1/rndbytes)** (1), [http://dktools.sourceforge.net/edbp.html](http://dktools.sourceforge.net/edbp.html)