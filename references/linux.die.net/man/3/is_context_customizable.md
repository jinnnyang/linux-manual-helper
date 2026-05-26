---
title: is_context_customizable(3) - Linux man page
source: "https://linux.die.net/man/3/is_context_customizable"
---

# is_context_customizable(3) - Linux man page

## Name

is_context_customizable - check whether SELinux context type is customizable by the administrator.

## Synopsis

**#include <selinux/selinux.h>**

**int is_context_customizable(security_context_t scon);**

## Description

**is_context_customizable**

This function checks whether the type of scon is in the /etc/selinux/SELINUXTYPE/context/customizable_types file. A customizable type is a file context type that administrators set on files, usually to allow certain domains to share the file content. restorecon and setfiles, by default, leave these context in place.

## Return Value

returns 1 if security context is customizable or 0 if it is not. returns -1 on error

## File

/etc/selinux/SELINUXTYPE/context/customizable_types

## See Also

***[selinux](https://linux.die.net/man/8/selinux)** (8)*