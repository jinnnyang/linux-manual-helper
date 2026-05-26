---
title: "vfs_dirsort(8): Sort directory contents - Linux man page"
source: "https://linux.die.net/man/8/vfs_dirsort"
---

# vfs_dirsort(8) - Linux man page

## Name

vfs_dirsort - Sort directory contents

## Synopsis

vfs objects = dirsort

## Description

This VFS module is part of the **[samba](https://linux.die.net/man/7/samba)** (7) suite.

The vfs_dirsort module sorts directory entries alphabetically before sending them to the client.

Please be aware that adding this module might have negative performance implications for large directories.

## Examples

Sort directories for all shares:

: 
  ```
  [global]
  ```
: **vfs objects = dirsort**

## Version

This man page is correct for version 3.3 of the Samba suite.

## Author

The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.