---
title: "blksize(1): Correct block size of data stream - Linux man page"
source: "https://linux.die.net/man/1/blksize"
---

# blksize(1) - Linux man page

## Name

blksize - Correct block size of data stream.

## Synopsis

```
blksize [<size>]
```

## Description

The program reads data from standard input and write the same data to standard output.

Write operations to output use a fixed block size, either the size specified as command line argument or 512.

The output data stream can be used by dd to write to a disk or disk partition.

## Return Value

The program returns exit status 0 on success, all other values indicate an error.

## Example

To clone from one computer to another use

```
dd if=/dev/sda | gzip -9 | nc -w 30 -l 9876
```

on the sender side and

```
nc -w 30 ... 9876 | gzip -dc | blksize 512 | dd of=/dev/sda
```

on the receiver side.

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

**[nc](https://linux.die.net/man/1/nc)** (1), **[dd](https://linux.die.net/man/1/dd)** (1), **[gzip](https://linux.die.net/man/1/gzip)** (1), **[tcptool](https://linux.die.net/man/1/tcptool)** (1). [http://dktools.sourceforge.net/blksize.html](http://dktools.sourceforge.net/blksize.html)