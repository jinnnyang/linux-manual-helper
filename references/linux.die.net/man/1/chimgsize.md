---
title: chimgsize(1) - Linux man page
source: "https://linux.die.net/man/1/chimgsize"
---

# chimgsize(1) - Linux man page

## Name

chimgsize - Suggest width and height values for image resize operations

## Synopsis

chimgsize [-w [ *widthmin* :] *widthmax* ] *width height*

chimgsize [-w [ *widthmin* :] *widthmax* ] *image*

## Description

The program suggests width/height combinations to resize an image. The suggestions have the same aspect ratio as the original image. If a maximum width *widthmax* is specified -- and optionally a minimum width *widthmin* -- the program only suggests combinations for this range.

If no maximum width is specified the program suggests sizes for decreasing the image size.

Each suggestion is shown in one line containing classification, width and height.

The suggestions are classified as follows:

If the scale factor is not a natural number the first character in the line is ''-''.

If the scale factor is a natural number but not a power of 2 the first character in the line is ''+''.

If the scale factor is a power of 2 the first character in the line is ''*''.

## Return Value

The program returns exit code 0 on success, a positive value on errors.

## See Also

[http://dktools.sourceforge.net/chimgsize.html](http://dktools.sourceforge.net/chimgsize.html)

## Author

Dirk Krause

## Copyright And License

Copyright © 2008, Dirk Krause All rights reserved.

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

2008/12/15