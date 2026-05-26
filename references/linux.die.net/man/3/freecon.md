---
title: freecon(3) - Linux man page
source: "https://linux.die.net/man/3/freecon"
---

# freecon(3) - Linux man page

## Name

freecon, freeconary - free memory associated with SELinux security contexts.

## Synopsis

**#include <selinux/selinux.h>**

**void freecon(security_context_t** *con* **);**

**void freeconary(security_context_t *** *con* **);**

## Description

**freecon** frees the memory allocated for a security context.

**freeconary** frees the memory allocated for a context array.

If *con* is NULL, no operation is performed.

## See Also

***[selinux](https://linux.die.net/man/8/selinux)** (8)*

## Referenced By

**[avc_context_to_sid](https://linux.die.net/man/3/avc_context_to_sid)** (3), **[get_ordered_context_list](https://linux.die.net/man/3/get_ordered_context_list)** (3), **[getcon](https://linux.die.net/man/3/getcon)** (3), **[getexeccon](https://linux.die.net/man/3/getexeccon)** (3), **[getfilecon](https://linux.die.net/man/3/getfilecon)** (3), **[matchmediacon](https://linux.die.net/man/3/matchmediacon)** (3), **[matchpathcon](https://linux.die.net/man/3/matchpathcon)** (3), **[matchpathcon_checkmatches](https://linux.die.net/man/3/matchpathcon_checkmatches)** (3), **[selabel_lookup](https://linux.die.net/man/3/selabel_lookup)** (3), **[selinux_file_context_verify](https://linux.die.net/man/3/selinux_file_context_verify)** (3), **[selinux_lsetfilecon_default](https://linux.die.net/man/3/selinux_lsetfilecon_default)** (3), **[selinux_set_callback](https://linux.die.net/man/3/selinux_set_callback)** (3), **[set_matchpathcon_printf](https://linux.die.net/man/3/set_matchpathcon_printf)** (3), **[setfilecon](https://linux.die.net/man/3/setfilecon)** (3), **[setfscreatecon](https://linux.die.net/man/3/setfscreatecon)** (3), **[setkeycreatecon](https://linux.die.net/man/3/setkeycreatecon)** (3), **[setsockcreatecon](https://linux.die.net/man/3/setsockcreatecon)** (3)