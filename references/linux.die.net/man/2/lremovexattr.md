---
title: "lremovexattr(2): remove extended attrib - Linux man page"
source: "https://linux.die.net/man/2/lremovexattr"
---

# lremovexattr(2) - Linux man page

## Name

removexattr, lremovexattr, fremovexattr - remove an extended attribute

## Synopsis

```
#include <sys/types.h>
#include <attr/xattr.h>

int removexattr(const char *  path  , const char *  name  );
int lremovexattr(const char *  path  , const char *  name  );
int fremovexattr(int   fd  , const char *  name  );
```

## Description

Extended attributes are *name* :value pairs associated with inodes (files, directories, symbolic links, etc.). They are extensions to the normal attributes which are associated with all inodes in the system (i.e., the **[stat](https://linux.die.net/man/2/stat)** (2) data). A complete overview of extended attributes concepts can be found in **[attr](https://linux.die.net/man/5/attr)** (5).

**removexattr** () removes the extended attribute identified by *name* and associated with the given *path* in the file system.

**lremovexattr** () is identical to **removexattr** (), except in the case of a symbolic link, where the extended attribute is removed from the link itself, not the file that it refers to.

**fremovexattr** () is identical to **removexattr** (), only the extended attribute is removed from the open file referred to by *fd* (as returned by **[open](https://linux.die.net/man/2/open)** (2)) in place of *path* .

An extended attribute name is a simple null-terminated string. The *name* includes a namespace prefix; there may be several, disjoint namespaces associated with an individual inode.

## Return Value

On success, zero is returned. On failure, -1 is returned and *errno* is set appropriately.

## Errors

**ENOATTR**

: The named attribute does not exist. ( **ENOATTR** is defined to be a synonym for **ENODATA** in *<attr/xattr.h>* .)

**ENOTSUP**
: Extended attributes are not supported by the file system, or are disabled.

In addition, the errors documented in **[stat](https://linux.die.net/man/2/stat)** (2) can also occur.

## Versions

These system calls have been available on Linux since kernel 2.4; glibc support is provided since version 2.3.

## Conforming To

These system calls are Linux-specific.

## See Also

**[getfattr](https://linux.die.net/man/1/getfattr)** (1), **[setfattr](https://linux.die.net/man/1/setfattr)** (1), **[getxattr](https://linux.die.net/man/2/getxattr)** (2), **[listxattr](https://linux.die.net/man/2/listxattr)** (2), **[open](https://linux.die.net/man/2/open)** (2), **[setxattr](https://linux.die.net/man/2/setxattr)** (2), **[stat](https://linux.die.net/man/2/stat)** (2), **[attr](https://linux.die.net/man/5/attr)** (5), **[symlink](https://linux.die.net/man/7/symlink)** (7)