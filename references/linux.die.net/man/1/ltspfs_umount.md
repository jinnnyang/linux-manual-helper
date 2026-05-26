---
title: ltspfs_umount(1) - Linux man page
source: "https://linux.die.net/man/1/ltspfs_umount"
---

# ltspfs_umount(1) - Linux man page

## Name

ltspfs_umount -- unmounts local filesystem exported over ltspfs

## Synopsis

**ltspfs_umount** <mountpoint>

## Description

**ltspfs_umount** is called by ***[ltspfsd](https://linux.die.net/man/1/ltspfsd)** (1)* when an ltspfs filesystem is no longer used or idle. This program is not intended to be run manually.

## See Also

***[ltspfs](https://linux.die.net/man/1/ltspfs)** (1)* , ***[ltspfsd](https://linux.die.net/man/1/ltspfsd)** (1)* , ***[ltspfs_mount](https://linux.die.net/man/1/ltspfs_mount)** (1)*

## Author

This manual page was written by Vagrant Cascadian [vagrant@freegeek.org](mailto:vagrant@freegeek.org) for the **Debian** system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.

On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.