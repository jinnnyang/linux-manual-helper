---
title: "getgid(2): group identity - Linux man page"
source: "https://linux.die.net/man/2/getgid"
---

# getgid(2) - Linux man page

## Name

getgid, getegid - get group identity

## Synopsis

**#include <[unistd.h](https://linux.die.net/include/unistd.h)>**  
**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**

**gid_t getgid(void);**  
**gid_t getegid(void);**

## Description

**getgid** () returns the real group ID of the calling process.

**getegid** () returns the effective group ID of the calling process.

## Errors

These functions are always successful.

## Conforming to

POSIX.1-2001, 4.3BSD.

## Notes

The original Linux **getgid** () and **getegid** () system calls supported only 16-bit group IDs. Subsequently, Linux 2.4 added **getgid32** () and **getegid32** (), supporting 32-bit IDs. The glibc **getgid** () and **getegid** () wrapper functions transparently deal with the variations across kernel versions.

## See Also

***[getresgid](https://linux.die.net/man/2/getresgid)** (2)* , ***[setgid](https://linux.die.net/man/2/setgid)** (2)* , ***[setregid](https://linux.die.net/man/2/setregid)** (2)* , ***[credentials](https://linux.die.net/man/7/credentials)** (7)*

## Referenced By

**[awk](https://linux.die.net/man/1/awk)** (1), **[ksh](https://linux.die.net/man/1/ksh)** (1), **[mksh](https://linux.die.net/man/1/mksh)** (1), **[ps](https://linux.die.net/man/1/ps)** (1), **[setgroups](https://linux.die.net/man/2/setgroups)** (2), **[setreuid](https://linux.die.net/man/2/setreuid)** (2)