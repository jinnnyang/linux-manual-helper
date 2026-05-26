---
title: "cpmchmod(1): change file mode on CP/M files - Linux man page"
source: "https://linux.die.net/man/1/cpmchmod"
---

# cpmchmod(1) - Linux man page

## Name

cpmchmod - change file mode on CP/M files

## Synopsis

**cpmchmod** [ **-f** *format* ] *image mode file-pattern* ...

## Description

**Cpmchmod** changes the file mode for files on CP/M files.

## Options

**-f** *format*

: Use the given CP/M disk *format* instead of the default format.

*mode*

Octal file mode, as used in **[chmod](https://linux.die.net/man/1/chmod)** (1).

## Return Value

Upon successful completion, exit code 0 is returned.

## Errors

Any errors are indicated by exit code 1.

## Files

/usr/share/cpmtools/diskdefs

CP/M disk format definitions

## Authors

This program is copyright 1997-2009 Michael Haardt <[michael@moria.de](mailto:michael@moria.de)> and copyright 2000, 2001 John Elliott <[jce@seasip.demon.co.uk](mailto:jce@seasip.demon.co.uk)>.

This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.

This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

You should have received a copy of the GNU General Public License along with this program. If not, write to the Free Software Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307, USA.

## See Also

**[cpmls](https://linux.die.net/man/1/cpmls)** (1), **[chmod](https://linux.die.net/man/1/chmod)** (1), **[cpm](https://linux.die.net/man/5/cpm)** (5)

## Referenced By

**[cpmchattr](https://linux.die.net/man/1/cpmchattr)** (1)