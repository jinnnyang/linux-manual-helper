---
title: security_disable(3) - Linux man page
source: "https://linux.die.net/man/3/security_disable"
---

# security_disable(3) - Linux man page

## Name

security_disable - disable the SELinux kernel code at runtime.

## Synopsis

**#include <selinux/selinux.h>**

**int security_disable(void);**

## Description

**security_disable** disables the SELinux kernel code, unregisters selinuxfs from /proc/filesystems, and then unmounts /selinux.

This function can only be called at runtime and prior to the initial policy load. After the initial policy load, the SELinux kernel code cannot be disabled, but only placed in "permissive" mode by using *****setenforce** (1)*** **.**

## Return Value

**security_disable** returns zero on success or -1 on error.

## Author

This manual page has been written by Guido Trentalancia <[guido@trentalancia.com](mailto:guido@trentalancia.com)>

## See Also

***[selinux](https://linux.die.net/man/8/selinux)** (8)* , ***setenforce*** *(3)*

## Referenced By

**[security_mkload_policy](https://linux.die.net/man/3/security_mkload_policy)** (3)