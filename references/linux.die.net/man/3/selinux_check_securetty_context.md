---
title: selinux_check_securetty_context(3) - Linux man page
source: "https://linux.die.net/man/3/selinux_check_securetty_context"
---

# selinux_check_securetty_context(3) - Linux man page

## Name

selinux_check_securetty_context - check whether a SELinux tty security context is defined as a securetty context

## Synopsis

**#include <selinux/selinux.h>**

**int selinux_check_securetty_context(security_context_t** *tty_context* **);**

## Description

**selinux_check_securetty_context** returns 0 if tty_context is a securetty context returns < 0 otherwise.

## See Also

***[selinux](https://linux.die.net/man/8/selinux)** (8)*