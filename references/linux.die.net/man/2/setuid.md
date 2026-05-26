---
title: "setuid(2): set user identity - Linux man page"
source: "https://linux.die.net/man/2/setuid"
---

# setuid(2) - Linux man page

## Name

setuid - set user identity

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include <[unistd.h](https://linux.die.net/include/unistd.h)>**

**int setuid(uid_t** *uid* **);**

## Description

**setuid** () sets the effective user ID of the calling process. If the effective UID of the caller is root, the real UID and saved set-user-ID are also set.

Under Linux, **setuid** () is implemented like the POSIX version with the **_POSIX_SAVED_IDS** feature. This allows a set-user-ID (other than root) program to drop all of its user privileges, do some un-privileged work, and then reengage the original effective user ID in a secure manner.

If the user is root or the program is set-user-ID-root, special care must be taken. The **setuid** () function checks the effective user ID of the caller and if it is the superuser, all process-related user ID's are set to *uid* . After this has occurred, it is impossible for the program to regain root privileges.

Thus, a set-user-ID-root program wishing to temporarily drop root privileges, assume the identity of an unprivileged user, and then regain root privileges afterward cannot use **setuid** (). You can accomplish this with ***[seteuid](https://linux.die.net/man/2/seteuid)** (2)* .

## Return Value

On success, zero is returned. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EAGAIN**
: The *uid* does not match the current uid and *uid* brings process over its **RLIMIT_NPROC** resource limit.

**EPERM**
: The user is not privileged (Linux: does not have the **CAP_SETUID** capability) and *uid* does not match the real UID or saved set-user-ID of the calling process.

## Conforming to

SVr4, POSIX.1-2001. Not quite compatible with the 4.4BSD call, which sets all of the real, saved, and effective user IDs.

## Notes

Linux has the concept of the file system user ID, normally equal to the effective user ID. The **setuid** () call also sets the file system user ID of the calling process. See ***[setfsuid](https://linux.die.net/man/2/setfsuid)** (2)* .

If *uid* is different from the old effective UID, the process will be forbidden from leaving core dumps.

The original Linux **setuid** () system call supported only 16-bit user IDs. Subsequently, Linux 2.4 added **setuid32** () supporting 32-bit IDs. The glibc **setuid** () wrapper function transparently deals with the variation across kernel versions.

## See Also

***[getuid](https://linux.die.net/man/2/getuid)** (2)* , ***[seteuid](https://linux.die.net/man/2/seteuid)** (2)* , ***[setfsuid](https://linux.die.net/man/2/setfsuid)** (2)* , ***[setreuid](https://linux.die.net/man/2/setreuid)** (2)* , ***[capabilities](https://linux.die.net/man/7/capabilities)** (7)* , ***[credentials](https://linux.die.net/man/7/credentials)** (7)*

## Referenced By

**[access](https://linux.die.net/man/2/access)** (2), **[capsh](https://linux.die.net/man/1/capsh)** (1), **[ci](https://linux.die.net/man/1/ci)** (1), **[euidaccess](https://linux.die.net/man/3/euidaccess)** (3), **[geteuid](https://linux.die.net/man/2/geteuid)** (2), **[getresuid](https://linux.die.net/man/2/getresuid)** (2), **[milter-regex](https://linux.die.net/man/8/milter-regex)** (8), **[mlmmj-sub](https://linux.die.net/man/1/mlmmj-sub)** (1), **[named](https://linux.die.net/man/8/named)** (8), **[nutupsdrv](https://linux.die.net/man/8/nutupsdrv)** (8), **[pmpost](https://linux.die.net/man/1/pmpost)** (1), **[setresuid](https://linux.die.net/man/2/setresuid)** (2), **[trickle](https://linux.die.net/man/1/trickle)** (1), **[ups.conf](https://linux.die.net/man/5/ups.conf)** (5), **[upsdrvctl](https://linux.die.net/man/8/upsdrvctl)** (8), **[upslog](https://linux.die.net/man/8/upslog)** (8)