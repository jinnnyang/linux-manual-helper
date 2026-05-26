---
title: "cpmls(1): sorted contents of directory - Linux man page"
source: "https://linux.die.net/man/1/cpmls"
---

# cpmls(1) - Linux man page

## Name

cpmls - list sorted contents of directory

## Synopsis

**cpmls** [ **-d** | **-D** | **-F** | **-A** | **-l** [ **-c** ][ **-i** ]] [ **-f** *format* ] *image* [ *file-pattern* ...]

## Description

**Cpmls** lists the sorted contents of the directory.

## Options

**-f** *format*

: Use the given CP/M disk *format* instead of the default format.

**-d**

Old CP/M 2.2 dir output.

**-D**

P2DOS 2.3 ddir-like output.

**-F**

CP/M 3.x dir output.

**-A**

E2fs lsattr-like output.

**-l**

Long UNIX-style directory listing including size, time stamp and user number.

**-c**

Output the creation time, not the modification time.

**-i**

Print index number of each file.

## Return Value

Upon successful completion, exit code 0 is returned.

## Errors

Any errors are indicated by exit code 1.

## Files

/usr/share/cpmtools/diskdefs

CP/M disk format definitions

## Authors

This program is copyright 1997-2009 Michael Haardt <[michael@moria.de](mailto:michael@moria.de)>. The Windows port is copyright 2000, 2001 John Elliott <[jce@seasip.demon.co.uk](mailto:jce@seasip.demon.co.uk)>.

This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.

This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

You should have received a copy of the GNU General Public License along with this program. If not, write to the Free Software Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307, USA.

## See Also

**[cpmcp](https://linux.die.net/man/1/cpmcp)** (1), **[cpm](https://linux.die.net/man/5/cpm)** (5)

## Referenced By

**[cpmchattr](https://linux.die.net/man/1/cpmchattr)** (1), **[cpmchmod](https://linux.die.net/man/1/cpmchmod)** (1), **[cpmrm](https://linux.die.net/man/1/cpmrm)** (1), **[fsed.cpm](https://linux.die.net/man/1/fsed.cpm)** (1), **[mkfs.cpm](https://linux.die.net/man/1/mkfs.cpm)** (1)