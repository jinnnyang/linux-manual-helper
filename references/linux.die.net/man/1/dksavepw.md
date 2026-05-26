---
title: "dksavepw(1): save password to file - Linux man page"
source: "https://linux.die.net/man/1/dksavepw"
---

# dksavepw(1) - Linux man page

## Name

dksavepw - save a password to file

## Synopsis

```
uid [I<options>] I<filename>
```

## Description

The program reads a passowrd from a terminal and saves the password to file. Keyboard echo is turned off while reading the password. If the program fails to turn off keyboard echo, a message is printed and the user is asked whether or not to continue.

## Options

**-f**

forces operation. If the program fails to turn keyboard echo off no messages is printed and no question asked.

**-n**

appends a newline after the password in the file.

## Return Value

On successfull completion the program returns 0, otherwise 1.

## See Also

[http://dktools.sourceforge.net/dksavepw.html](http://dktools.sourceforge.net/dksavepw.html)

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