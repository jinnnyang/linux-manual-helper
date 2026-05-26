---
title: "cpmcp(1): copy files from/to CP/M disks - Linux man page"
source: "https://linux.die.net/man/1/cpmcp"
---

# cpmcp(1) - Linux man page

## Name

cpmcp - copy files from and to CP/M disks

## Synopsis

**cpmcp** [ **-f** *format* ] [ **-p** ] [ **-t** ] *image user* **:** *file file* **  
cpmcp** [ **-f** *format* ] [ **-p** ] [ **-t** ] *image user* **:** *file* ... *directory* **  
cpmcp** [ **-f** *format* ] [ **-p** ] [ **-t** ] *image file user* **:** *file* **  
cpmcp** [ **-f** *format* ] [ **-p** ] [ **-t** ] *image file* ... *user* **:**

## Description

**cpmcp** copies one or more files to or from a CP/M disk. When copying multiple files, the last argument must be a drive or directory. The drive letter does not matter because the device is specified by the image, it is only used to specify which direction you want to copy. The user number is specified after the drive letter, if omitted user 0 is used.

You can use ***** and **?** in CP/M file names, which have the same meaning in **[sh](https://linux.die.net/man/1/sh)** (1) file name patterns.

## Options

**-f** *format*

: Use the given CP/M disk *format* instead of the default format.

**-p**

Preserve time stamps when copying files from CP/M to UNIX (not implemented for copying the other way so far).

**-t**

Convert text files between CP/M and UNIX conventions.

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