---
title: "kls(1): Krause's ls clone - Linux man page"
source: "https://linux.die.net/man/1/kls"
---

# kls(1) - Linux man page

## Name

kls - Krause's ls clone

## Synopsis

kls *options **file** (s)*

## Description

The kls program lists files and directories. The output column order is configurable.

## Options

**-o** *outputfile*

: writes output to the specified file instead of writing to standard output.

**-p** *column-order*
: 
  specifies the order of output columns. Each character in the *output-order* string represents one of the following fields:
  
  ```
  n ... file name
  s ... file size in bytes
  t ... file type
  p ... permissions
  x ... message digest (see -m)
  l ... number of links
  c ... creation time stamp
  m ... modification time stamp
  a ... access time stamp
  u ... user ID
  g ... group ID
  d ... device number
  r ... relative device number
  i ... inode number
  ```

**-m** *digest-type*
: 
  chooses a message digest type. The following digests can be used:
  
  ```
  MD5   ... RSA Data Security, Inc. MD5 Message-Digest
  SHA-1 ... SHA-1 message digest
  ```

**-r**

runs recursively (traverses all sub-directories).
**-t** *file-types*
: 
  produces output only for the specified file types. Each character in the *file-types* string represents one file type:
  
  ```
  f ... regular files
  d ... directories
  p ... pipes
  c ... character special files
  b ... block special files
  s ... sockets
  o ... all types not named above.
  ```

**-l** *symlink-depth*
: restricts the number of symbolic links kls follows when traversing directories recursively.

**-d** *directory-handling*
: 
  decides how to handle directories specified on the command line. Use one of the following characters (or combine them):
  
  ```
  d ... give information about the directory itself
  c ... give information about the directory contents
  ```

**-f**

restricts recursive directory traversal to stay on the current file system.

**-s**

shows a summary.
**-c** *options*
: configures the specified options as permanent options.

**-r** ...
: ignores the permanent options.

**-u**

removes all permanent options.

## Return Value

The program returns exit code 0 on success, a positive value on errors.

## Caveats

The program lists file owners and groups only by ID , not by name.

## See Also

[http://dktools.sourceforge.net/kls.html](http://dktools.sourceforge.net/kls.html)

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