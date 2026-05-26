---
title: "setgid32(2): set group identity - Linux man page"
source: "https://linux.die.net/man/2/setgid32"
---

# setgid32(2) - Linux man page

## Name

setgid - set group identity

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include <[unistd.h](https://linux.die.net/include/unistd.h)>**

**int setgid(gid_t** *gid* **);**

## Description

**setgid** () sets the effective group ID of the calling process. If the caller is the superuser, the real GID and saved set-group-ID are also set.

Under Linux, **setgid** () is implemented like the POSIX version with the **_POSIX_SAVED_IDS** feature. This allows a set-group-ID program that is not set-user-ID-root to drop all of its group privileges, do some un-privileged work, and then reengage the original effective group ID in a secure manner.

## Return Value

On success, zero is returned. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EPERM**
: The calling process is not privileged (does not have the **CAP_SETGID** capability), and *gid* does not match the real group ID or saved set-group-ID of the calling process.

## Conforming to

SVr4, POSIX.1-2001.

## Notes

The original Linux **setgid** () system call supported only 16-bit group IDs. Subsequently, Linux 2.4 added **setgid32** () supporting 32-bit IDs. The glibc **setgid** () wrapper function transparently deals with the variation across kernel versions.

## See Also

***[getgid](https://linux.die.net/man/2/getgid)** (2)* , ***[setegid](https://linux.die.net/man/2/setegid)** (2)* , ***[setregid](https://linux.die.net/man/2/setregid)** (2)* , ***[capabilities](https://linux.die.net/man/7/capabilities)** (7)* , ***[credentials](https://linux.die.net/man/7/credentials)** (7)*