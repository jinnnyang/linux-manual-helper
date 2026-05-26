---
title: is_selinux_enabled(3) - Linux man page
source: "https://linux.die.net/man/3/is_selinux_enabled"
---

# is_selinux_enabled(3) - Linux man page

## Name

is_selinux_enabled - check whether SELinux is enabled

## Name

is_selinux_mls_enabled - check whether SELinux is enabled for (Multi Level Securty) MLS

## Synopsis

**#include <selinux/selinux.h>**

**int is_selinux_enabled();**

**int is_selinux_mls_enabled();**

## Description

**is_selinux_enabled** returns 1 if SELinux is running or 0 if it is not. On error, -1 is returned.

**is_selinux_mls_enabled** returns 1 if SELinux is running in MLS mode or 0 if it is not.

## See Also

***[selinux](https://linux.die.net/man/8/selinux)** (8)*