---
title: "seteuid(2): set effective user/group ID - Linux man page"
source: "https://linux.die.net/man/2/seteuid"
---

# seteuid(2) - Linux man page

## Name

seteuid, setegid - set effective user or group ID

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>  
#include <[unistd.h](https://linux.die.net/include/unistd.h)>**

**int seteuid(uid_t** *euid* **);  
int setegid(gid_t** *egid* **);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**seteuid** (), **setegid** ():
: _BSD_SOURCE || _POSIX_C_SOURCE >= 200112L || _XOPEN_SOURCE >= 600

## Description

**seteuid** () sets the effective user ID of the calling process. Unprivileged user processes may only set the effective user ID to the real user ID, the effective user ID or the saved set-user-ID.

Precisely the same holds for **setegid** () with "group" instead of "user".

## Return Value

On success, zero is returned. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EPERM**

The calling process is not privileged (Linux: does not have the **CAP_SETUID** capability in the case of **seteuid** (), or the **CAP_SETGID** capability in the case of **setegid** ()) and *euid* (respectively, *egid* ) is not the real user (group) ID, the effective user (group) ID, or the saved set-user-ID (saved set-group-ID).

## Conforming To

4.3BSD, POSIX.1-2001.

## Notes

Setting the effective user (group) ID to the saved set-user-ID (saved set-group-ID) is possible since Linux 1.1.37 (1.1.38). On an arbitrary system one should check **_POSIX_SAVED_IDS** .

Under libc4, libc5 and glibc 2.0 **seteuid(** *euid* **)** is equivalent to **setreuid(-1,** *euid* **)** and hence may change the saved set-user-ID. Under glibc 2.1 and later it is equivalent to **setresuid(-1,** *euid* **, -1)** and hence does not change the saved set-user-ID. Analogous remarks hold for **setegid** (), with the difference that the change in implementation from **setregid(-1,** *egid* **)** to **setresgid(-1,** *egid* **, -1)** occurred in glibc 2.2 or 2.3 (dependeing on the hardware architecture).

According to POSIX.1, **seteuid** () ( **setegid** ()) need not permit *euid* ( *egid* ) to be the same value as the current effective user (group) ID, and some implementations do not permit this.

## See Also

**[geteuid](https://linux.die.net/man/2/geteuid)** (2), **[setresuid](https://linux.die.net/man/2/setresuid)** (2), **[setreuid](https://linux.die.net/man/2/setreuid)** (2), **[setuid](https://linux.die.net/man/2/setuid)** (2), **[capabilities](https://linux.die.net/man/7/capabilities)** (7), **[credentials](https://linux.die.net/man/7/credentials)** (7)

## Referenced By

**[archivemail](https://linux.die.net/man/1/archivemail)** (1), **[dircproxy](https://linux.die.net/man/1/dircproxy)** (1), **[inndstart](https://linux.die.net/man/8/inndstart)** (8), **[proc](https://linux.die.net/man/5/proc)** (5), **[pthreads](https://linux.die.net/man/7/pthreads)** (7), **[sockd.conf](https://linux.die.net/man/5/sockd.conf)** (5)