---
title: sepol_check_context(3) - Linux man page
source: "https://linux.die.net/man/3/sepol_check_context"
---

# sepol_check_context(3) - Linux man page

## Name

sepol_check_context - Check the validity of a security context against a binary policy.

## Synopsis

**#include <sepol/sepol.h>**

**int sepol_check_context(const char *** *context* **);**

**int sepol_set_policydb_from_file(FILE *** *fp* **);**

## Description

**sepol_check_context** checks the validity of a security context against a binary policy previously loaded from a file via **sepol_set_policydb_from_file.** It is used by **setfiles -c** to validate a file contexts configuration against the binary policy upon policy builds. For validating a context against the active policy on a SELinux system, use **security_check_context** from libselinux instead.

## Return Value

Returns 0 on success or -1 with errno set otherwise.

## Referenced By

**[set_matchpathcon_printf](https://linux.die.net/man/3/set_matchpathcon_printf)** (3)