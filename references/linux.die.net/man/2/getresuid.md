---
title: getresuid(2) - Linux man page
source: "https://linux.die.net/man/2/getresuid"
---

# getresuid(2) - Linux man page

## Name

getresuid, getresgid - get real, effective and saved user/group IDs

## Synopsis

**#define _GNU_SOURCE** /* See ***[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)* */  
**#include <[unistd.h](https://linux.die.net/include/unistd.h)>**

**int getresuid(uid_t *** *ruid* **, uid_t *** *euid* **, uid_t *** *suid* **);**  
**int getresgid(gid_t *** *rgid* **, gid_t *** *egid* **, gid_t *** *sgid* **);**

## Description

**getresuid** () returns the real UID, the effective UID, and the saved set-user-ID of the calling process, in the arguments *ruid* , *euid* , and *suid* , respectively. **getresgid** () performs the analogous task for the process's group IDs.

## Return Value

On success, zero is returned. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EFAULT**
: One of the arguments specified an address outside the calling program's address space.

## Versions

These system calls appeared on Linux starting with kernel 2.1.44.

The prototypes are given by glibc since version 2.3.2, provided **_GNU_SOURCE** is defined.

## Conforming to

These calls are nonstandard; they also appear on HP-UX and some of the BSDs.

## Notes

The original Linux **getresuid** () and **getresgid** () system calls supported only 16-bit user and group IDs. Subsequently, Linux 2.4 added **getresuid32** () and **getresgid32** (), supporting 32-bit IDs. The glibc **getresuid** () and **getresgid** () wrapper functions transparently deal with the variations across kernel versions.

## See Also

***[getuid](https://linux.die.net/man/2/getuid)** (2)* , ***[setresuid](https://linux.die.net/man/2/setresuid)** (2)* , ***[setreuid](https://linux.die.net/man/2/setreuid)** (2)* , ***[setuid](https://linux.die.net/man/2/setuid)** (2)* , ***[credentials](https://linux.die.net/man/7/credentials)** (7)*

## Referenced By

**[auditctl](https://linux.die.net/man/8/auditctl)** (8), **[geteuid](https://linux.die.net/man/2/geteuid)** (2)