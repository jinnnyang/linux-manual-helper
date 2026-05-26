---
title: vfs_notify_fam(8) - Linux man page
source: "https://linux.die.net/man/8/vfs_notify_fam"
---

# vfs_notify_fam(8) - Linux man page

## Name

vfs_notify_fam - FAM support for file change notifications

## Synopsis

vfs objects = notify_fam

## Description

This VFS module is part of the **[samba](https://linux.die.net/man/7/samba)** (7) suite.

The vfs_notify_fam module makes use of the system FAM (File Alteration Monitor) daemon to implement file change notifications for Windows clients. FAM is generally present only on IRIX and some BSD systems.

This module is not stackable.

## Examples

Support FAM notifications globally:

: 
  ```
  [global]
  ```
: **vfs objects = notify_fam**

## Version

This man page is correct for version 3.0.25 of the Samba suite.

## Author

The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.