---
title: "ltspfsmounter(1): mount fuse based filesystems - Linux man page"
source: "https://linux.die.net/man/1/ltspfsmounter"
---

# ltspfsmounter(1) - Linux man page

## Name

ltspfsmounter -- mount fuse based filesystems

## Synopsis

**ltspfsmounter**

## Description

This manual page documents briefly the **ltspfsmounter** command.

**ltspfsmounter** is a program that mounts fuse based filesystems that got exported by **ltspfsd** from a thin client it uses ltspfs and the lbmount suid wrapper to bind mount them to /media. This program is not intended to be run manually, but by udev scripts from the ltspfsd package installed on a thin client.

## Options

Usage: ltspfsmounter mountpoint [add|remove|cleanup]

## See Also

*ltspfs (1)* . *lbmount (1)* .

## Author

This manual page was written by Oliver Grawert [ogra@ubuntu.com](mailto:ogra@ubuntu.com) for the **Debian** system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.

On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.