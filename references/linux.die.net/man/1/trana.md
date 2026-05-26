---
title: "trana(1): Tracecc output analysis helper - Linux man page"
source: "https://linux.die.net/man/1/trana"
---

# trana(1) - Linux man page

## Name

trana - Tracecc output analysis helper.

## Synopsis

```
trana [<options>] [ <inputfile> [<outputfile>] ]
```

## Description

The trana program reformats a file containing tracecc debug information for easier inspection.

## Options

**-h**

Show a help text.
Long option: **--help**
**-v**

Show the version number.
Long Option: **--version**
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
**-m**

Create fold markers for vim.
Long option: **--marker=** *bool*
**-m-**

Do not create fold markers for vim.

**-p**

Transfer source position to output file.
Long option: **--position=** *bool*
**-p-**

Do not transfer the source position to the output file.

**-t**

Transfer only the lines containing the ''trace'' keyword to output.
Long option: **--trace-only=** *bool*
**-t-**

Transfer all lines to output.

**-n**

Prepend all lines by indent level.
Long option: **--numeric=** *bool*
**-n-**

Do not prepend the lines by indent level.

## Return Value

The program returns exit status 0 on success, any other value indicates an error.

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

**[tracecc](https://linux.die.net/man/1/tracecc)** (1), [http://dktools.sourceforge.net/tracecc.html](http://dktools.sourceforge.net/tracecc.html)

## Referenced By

**[dklibs](https://linux.die.net/man/3/dklibs)** (3)