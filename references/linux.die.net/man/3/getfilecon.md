---
title: "getfilecon(3): SELinux security context of file - Linux man page"
source: "https://linux.die.net/man/3/getfilecon"
---

# getfilecon(3) - Linux man page

## Name

getfilecon, fgetfilecon, lgetfilecon - get SELinux security context of a file

## Synopsis

**#include <selinux/selinux.h>**

**int getfilecon(const char *** *path* **, security_context_t *** *con* **);**

**int lgetfilecon(const char *** *path* **, security_context_t *** *con* **);**

**int fgetfilecon(int** *fd* **, security_context_t *** *con* **);**

## Description

**getfilecon** retrieves the context associated with the given path in the file system, the length of the context is returned.

**lgetfilecon** is identical to getfilecon, except in the case of a symbolic link, where the link itself is interrogated, not the file that it refers to.

**fgetfilecon** is identical to getfilecon, only the open file pointed to by filedes (as returned by ***[open](https://linux.die.net/man/2/open)** (2)* ) is interrogated in place of path.

The returned context should be freed with freecon if non-NULL.

## Return Value

On success, a positive number is returned indicating the size of the extended attribute value. On failure, -1 is returned and errno is set appropriately.

If the context does not exist, or the process has no access to this attribute, errno is set to ENODATA.

If extended attributes are not supported by the filesystem, or are dis- abled, errno is set to ENOTSUP.

The errors documented for the ***[stat](https://linux.die.net/man/2/stat)** (2)* system call are also applicable here.

## See Also

***[selinux](https://linux.die.net/man/8/selinux)** (8)* , ***[freecon](https://linux.die.net/man/3/freecon)** (3)* , ***[setfilecon](https://linux.die.net/man/3/setfilecon)** (3)* , ***[setfscreatecon](https://linux.die.net/man/3/setfscreatecon)** (3)*

## Referenced By

**[security_compute_av](https://linux.die.net/man/3/security_compute_av)** (3), **[string_to_security_class](https://linux.die.net/man/3/string_to_security_class)** (3)