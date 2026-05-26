---
title: selinux_lsetfilecon_default(3) - Linux man page
source: "https://linux.die.net/man/3/selinux_lsetfilecon_default"
---

# selinux_lsetfilecon_default(3) - Linux man page

## Name

selinux_lsetfilecon_default - set the file context to the system defaults.

## Synopsis

**#include <selinux/selinux.h>**

**int selinux_lsetfilecon_default(const char *** *path* **);**

## Description

**selinux_lsetfilecon_default** sets the file context to the system defaults.

## Return Value

Returns zero on success or -1 otherwise.

## See Also

***[selinux](https://linux.die.net/man/8/selinux)** (8)* , ***[selinux_file_context_cmp](https://linux.die.net/man/3/selinux_file_context_cmp)** (3)* , ***[selinux_file_context_verify](https://linux.die.net/man/3/selinux_file_context_verify)** (3)* , ***[matchpathcon](https://linux.die.net/man/3/matchpathcon)** (3)* , ***[freecon](https://linux.die.net/man/3/freecon)** (3)* , ***[setfilecon](https://linux.die.net/man/3/setfilecon)** (3)* , ***[setfscreatecon](https://linux.die.net/man/3/setfscreatecon)** (3)*