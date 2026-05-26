---
title: "create_module(2): create loadable module entry - Linux man page"
source: "https://linux.die.net/man/2/create_module"
---

# create_module(2) - Linux man page

## Name

create_module - create a loadable module entry

## Synopsis

```
#include <linux/module.h>
caddr_t create_module(const char *name, size_t size);
```

## Description

**Note** : This system call is present only in kernels before Linux 2.6.

**create_module** () attempts to create a loadable module entry and reserve the kernel memory that will be needed to hold the module. This system call requires privilege.

## Return Value

On success, returns the kernel address at which the module will reside. On error -1 is returned and *errno* is set appropriately.

## Errors

**EEXIST**
: A module by that name already exists.

**EFAULT**
: *name* is outside the program's accessible address space.

**EINVAL**
: The requested size is too small even for the module header information.

**ENOMEM**
: The kernel could not allocate a contiguous block of memory large enough for the module.

**ENOSYS**
: **create_module** () is not supported in this version of the kernel (e.g., the kernel is version 2.6 or later).

**EPERM**
: The caller was not privileged (did not have the **CAP_SYS_MODULE** capability).

## Versions

This system call is only present on Linux up until kernel 2.4; it was removed in Linux 2.6.

## Conforming to

**create_module** () is Linux-specific.

## See Also

***[delete_module](https://linux.die.net/man/2/delete_module)** (2)* , ***[init_module](https://linux.die.net/man/2/init_module)** (2)* , ***[query_module](https://linux.die.net/man/2/query_module)** (2)*

## Referenced By

**[get_kernel_syms](https://linux.die.net/man/2/get_kernel_syms)** (2), **[unimplemented](https://linux.die.net/man/2/unimplemented)** (2)