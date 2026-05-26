---
title: vfs_netatalk(8) - Linux man page
source: "https://linux.die.net/man/8/vfs_netatalk"
---

# vfs_netatalk(8) - Linux man page

## Name

vfs_netatalk - hide .AppleDouble files from CIFS clients

## Synopsis

vfs objects = netatalk

## Description

This VFS module is part of the **[samba](https://linux.die.net/man/7/samba)** (7) suite.

The vfs_netatalk VFS module dynamically hides .AppleDouble files, preventing spurious errors on some CIFS clients. .AppleDouble files may be created by historic implementations of AFP (Apple Filing Protocol) on servers.

This module is stackable.

## Examples

Hide .AppleDouble files on the [data] share:

: 
  ```
  [data]
  ```
: **vfs objects = netatalk**

## Caveats

This module is largely historic and unlikely to be of use in modern networks since current Apple systems are able to mount CIFS shares natively.

## Version

This man page is correct for version 3.0.25 of the Samba suite.

## Author

The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.