---
title: security_check_context(3) - Linux man page
source: "https://linux.die.net/man/3/security_check_context"
---

# security_check_context(3) - Linux man page

## Name

security_check_context - check the validity of a SELinux context

## Synopsis

**#include <selinux/selinux.h>**

**int security_check_context(security_context_t** *con* **);**

## Description

**security_check_context** returns 0 if SELinux is running and the context is valid, otherwise it returns -1.

## See Also

***[selinux](https://linux.die.net/man/8/selinux)** (8)*

## Referenced By

**[selabel_open](https://linux.die.net/man/3/selabel_open)** (3), **[set_matchpathcon_printf](https://linux.die.net/man/3/set_matchpathcon_printf)** (3)