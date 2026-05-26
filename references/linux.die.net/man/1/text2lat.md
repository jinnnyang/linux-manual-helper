---
title: "text2lat(1): Text to LaTeX converter - Linux man pagetemu"
source: "https://linux.die.net/man/1/text2lat"
---

# text2lat(1) - Linux man page

## Name

text2lat - Text to LaTeX converter.

## Synopsis

```
text2lat [<option>] [ <inputfile> [<outputfile>] ]
```

## Description

The program converts ASCII text to LaTeX source code. Some of the text characters (i.e. ''_'') can not be used literally, a LaTeX code (i.e. ''\textunderline{}'') must be used instead.

## Options

**-h**

Show a help text.
Long option: **--help**
**-v**

Show the version number.
Long option: **--version**
**-c**

Configure the program (set the options in the command line as permanent options).
Long option: **--configure**
**-C**

Show the permanent options.
Long option: **--show-configuration**
**-u**

Unconfigure, remove the permanent options set by the user.
Long option: **--unconfigure**
**-r**

Reset the program, skip permanent options set by the user and defaults set by the administrator, use built-in defaults instead.
This option must appear before any of the following options.

Long option: **--reset**
**-e** *encoding*
: Specify an input encoding, either ''latin-1'', ''utf-8'', or ''automatic''. For ''automatic'' the program inspects the LANG environment variable whether it ends on ''.UTF-8''.

**-n**

Converts newlines to ''\\'' and newline.

**-n-**

Passes newlines through without conversion to ''\\''.

**-s**

Converts spaces to ''~''.

?item

: **-s-**

Passes spaces through without conversion.

## Return Value

The program returns exit status code 0 on success, all other values indicate errors.

## Environment

**LANG**

is checked for ''.UTF-8'' when -e is set to ''automatic''.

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

**[echo2lat](https://linux.die.net/man/1/echo2lat)** (1), [http://dktools.sourceforge.net/text2lat.html](http://dktools.sourceforge.net/text2lat.html)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESENGwg4o3XHfhaK3mp85FuJQ&pixel=true) ![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQdU0wFxsz0E8mwCG6Ib7MPCbdWpr8rA24jbhokg3xhDmmc8BFqN7WqJ5nqrL9BqjCFyx8DLxzA71u7g9fbIIfn9TWDjQ)