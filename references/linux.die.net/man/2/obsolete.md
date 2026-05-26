---
title: "obsolete(2): obsolete system calls - Linux man page"
source: "https://linux.die.net/man/2/obsolete"
---

# obsolete(2) - Linux man page

## Name

oldfstat, oldlstat, oldstat, oldolduname, olduname - obsolete system calls

## Synopsis

Obsolete system calls.

## Description

The Linux 2.0 kernel implements these calls to support old executables. These calls return structures which have grown since their first implementation, but old executables must continue to receive old smaller structures.

Current executables should be linked with current libraries and never use these calls.

## Conforming to

These calls are unique to Linux and should not be used at all in new programs.

## See Also

***[fstat](https://linux.die.net/man/2/fstat)** (2)* , ***[lstat](https://linux.die.net/man/2/lstat)** (2)* , ***[stat](https://linux.die.net/man/2/stat)** (2)* , ***[uname](https://linux.die.net/man/2/uname)** (2)* , ***[unimplemented](https://linux.die.net/man/2/unimplemented)** (2)*

## Referenced By

**[undocumented](https://linux.die.net/man/2/undocumented)** (2)