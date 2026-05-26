---
title: getseuserbyname(3) - Linux man page
source: "https://linux.die.net/man/3/getseuserbyname"
---

# getseuserbyname(3) - Linux man page

## Name

getseuserbyname - get SELinux username and level for a given Linux username

## Synopsis

**#include <selinux/selinux.h>**

**int getseuserbyname(const char *** *linuxuser* **, char **** *selinuxuser* **, char **** *level* **);**

## Description

**getseuserbyname** retrieves the SELinux username and security level associated with a given Linux username. The SELinux username and security level can then be passed to other libselinux functions such as get_ordered_context_list_with_level and get_default_context_with_level.

The returned SELinux username and level should be freed by the caller using free.

## Return Value

On success, 0 is returned. On failure, -1 is returned and errno is set appropriately.

The errors documented for the ***[stat](https://linux.die.net/man/2/stat)** (2)* system call are also applicable here.

## See Also

***[selinux](https://linux.die.net/man/8/selinux)** (8)*