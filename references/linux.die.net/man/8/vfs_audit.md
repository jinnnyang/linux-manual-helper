---
title: vfs_audit(8) - Linux man page
source: "https://linux.die.net/man/8/vfs_audit"
---

# vfs_audit(8) - Linux man page

## Name

vfs_audit - record selected Samba VFS operations in the system log

## Synopsis

vfs objects = audit

## Description

This VFS module is part of the **[samba](https://linux.die.net/man/7/samba)** (7) suite.

The vfs_audit VFS module records selected client operations to the system log using **[syslog](https://linux.die.net/man/3/syslog)** (3).

The following Samba VFS operations are recorded:

: connect
: disconnect
: opendir
: mkdir
: rmdir
: open
: close
: rename
: unlink
: chmod
: fchmod
: chmod_acl
: fchmod_acl

This module is stackable.

## Options

audit:facility = FACILITY

: Log messages to the named **[syslog](https://linux.die.net/man/3/syslog)** (3) facility.

audit:priority = PRIORITY
: Log messages with the named **[syslog](https://linux.die.net/man/3/syslog)** (3) priority.

## Examples

Log operations on all shares using the LOCAL1 facility and NOTICE priority:

: 
  ```
  [global]
  ```
: 
  **vfs objects = audit**
  
  **audit:facility = LOCAL1**
  
  **audit:priority = NOTICE**

## Version

This man page is correct for version 3.0.25 of the Samba suite.

## Author

The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.

## Referenced By

**[vfs_extd_audit](https://linux.die.net/man/8/vfs_extd_audit)** (8)