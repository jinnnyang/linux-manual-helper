---
title: "cpmrm(1): remove files on CP/M disks - Linux man page"
source: "https://linux.die.net/man/1/cpmrm"
---

# cpmrm(1) - Linux man page

## Name

cpmrm - remove files on CP/M disks

## Synopsis

**cpmrm** [ **-f** *format* ] *image file-pattern* ...

## Description

**cpmrm** removes files from CP/M disks.

## Options

**-f** *format*

: Use the given CP/M disk *format* instead of the default format.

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

**[cpmls](https://linux.die.net/man/1/cpmls)** (1), **[cpm](https://linux.die.net/man/5/cpm)** (5)