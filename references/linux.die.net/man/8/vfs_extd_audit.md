---
title: vfs_extd_audit(8) - Linux man page
source: "https://linux.die.net/man/8/vfs_extd_audit"
---

# vfs_extd_audit(8) - Linux man page

## Name

vfs_extd_audit - record selected Samba VFS operations

## Synopsis

vfs objects = extd_audit

## Description

This VFS module is part of the **[samba](https://linux.die.net/man/7/samba)** (7) suite.

The extd_audit VFS module records selected client operations to both the **[smbd](https://linux.die.net/man/8/smbd)** (8) log and system log (using **[syslog](https://linux.die.net/man/3/syslog)** (3)).

Other than logging to the **[smbd](https://linux.die.net/man/8/smbd)** (8) log, vfs_extd_audit is identical to **[vfs_audit](https://linux.die.net/man/8/vfs_audit)** (8).

This module is stackable.

## Version

This man page is correct for version 3.0.25 of the Samba suite.

## Author

The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.