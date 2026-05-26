---
title: vfs_catia(8) - Linux man page
source: "https://linux.die.net/man/8/vfs_catia"
---

# vfs_catia(8) - Linux man page

## Name

vfs_catia - translate illegal characters in Catia filenames

## Synopsis

vfs objects = catia

## Description

This VFS module is part of the **[samba](https://linux.die.net/man/7/samba)** (7) suite.

The Catia CAD package commonly creates filenames that use characters that are illegal in CIFS filenames. The vfs_catia VFS module implements a fixed character mapping so that these files can be shared with CIFS clients.

This module is stackable.

## Examples

Map Catia filenames on the [CAD] share:

: 
  ```
  [CAD]
  ```
: 
  **path = /data/cad**
  
  **vfs objects = catia**

## Version

This man page is correct for version 3.0.25 of the Samba suite.

## Author

The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.