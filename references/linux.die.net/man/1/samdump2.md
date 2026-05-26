---
title: samdump2(1) - Linux man page
source: "https://linux.die.net/man/1/samdump2"
---

# samdump2(1) - Linux man page

## Name

**samdump2** retrieves syskey and extract hashes from Windows 2k/NT/XP/Vista SAM.

## Synopsis

samdump2 [-d] [-o file] <system hive> <sam hive>

## Options

**-d**
: enable debugging

**-h**
: display this help

**-o file**
: write output to file

## Example

samdump2 -o out /mnt/ntfs/WINDOWS/system32/config/SYSTEM /mnt/ntfs/WINDOWS/system32/config/sam

## Author

This manual page was written by Adam Cecile <[gandalf@le-vert.net](mailto:gandalf@le-vert.net)> for the Debian system (but may be used by others) and modified by Objectif Securite <[info@objectif-securite.ch](mailto:info@objectif-securite.ch)> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.

## See Also

*****ophcrack** (1)***

## Referenced By

**[bkhive](https://linux.die.net/man/1/bkhive)** (1)