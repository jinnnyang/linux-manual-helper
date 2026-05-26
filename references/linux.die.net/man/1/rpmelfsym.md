---
title: rpmelfsym(1) - Linux man page
source: "https://linux.die.net/man/1/rpmelfsym"
---

# rpmelfsym(1) - Linux man page

## Name

rpmelfsym - list symbols from object files in RPM packages

## Synopsis

**rpmelfsym** [ **-h** ] [ **-p** ] [ *FILE* ...] [ *DIR* ...]

## Description

**rpmelfsym** produces three-column output: file name, symbol type, and symbol name, as determined by **[nm](https://linux.die.net/man/1/nm)** (1). Only dynamically linked executable files and shared libraries are processed, and only dynamic symbols are listed. When processing a directory, an additional column is prepended to the output, which is typically RPM file basename.

## Options

**-p**

When processing a directory, list package names, not file names; furthermore, enable special treatment of packages with the same name; that is, process only the one with the latest version.

**-h**

Display this help and exit.

## Author

Written by Alexey Tourbin <[at@altlinux.org](mailto:at@altlinux.org)>.

## Copying

Copyright © 2005 Alexey Tourbin, ALT Linux Team.

This is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.

## See Also

**[rpmfile](https://linux.die.net/man/1/rpmfile)** (1), **[rpmpeek](https://linux.die.net/man/1/rpmpeek)** (1), **[nm](https://linux.die.net/man/1/nm)** (1)