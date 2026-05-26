---
title: "setfilecon(3): set SELinux security context - Linux man page"
source: "https://linux.die.net/man/3/setfilecon"
---

# setfilecon(3) - Linux man page

## Name

setfilecon, fsetfilecon, lsetfilecon - set SELinux security context

of a file

## Synopsis

**#include <selinux/selinux.h>**

**int setfilecon(const char *** *path* **, security_context_t** *con* **);**

**int lsetfilecon(const char *** *path* **, security_context_t** *con* **);**

**int fsetfilecon(int** *fd* **, security_context_t** *con* **);**

## Description

**setfilecon** sets the security context of the file system object.

**lsetfilecon** is identical to setfilecon, except in the case of a symbolic link, where the link itself has it's context set, not the file that it refers to.

**fsetfilecon** is identical to setfilecon, only the open file pointed to by filedes (as returned by ***[open](https://linux.die.net/man/2/open)** (2)* ) has it's context set in place of path.

## Return Value

On success, zero is returned. On failure, -1 is returned and errno is set appropriately.

If there is insufficient space remaining to store the extended attribute, errno is set to either ENOSPC, or EDQUOT if quota enforce- ment was the cause.

If extended attributes are not supported by the filesystem, or are dis- abled, errno is set to ENOTSUP.

The errors documented for the ***[stat](https://linux.die.net/man/2/stat)** (2)* system call are also applicable here.

## See Also

***selinux** (3)* , ***[freecon](https://linux.die.net/man/3/freecon)** (3)* , ***[getfilecon](https://linux.die.net/man/3/getfilecon)** (3)* , ***[setfscreatecon](https://linux.die.net/man/3/setfscreatecon)** (3)*

## Referenced By

**[matchpathcon](https://linux.die.net/man/3/matchpathcon)** (3), **[matchpathcon_checkmatches](https://linux.die.net/man/3/matchpathcon_checkmatches)** (3), **[selinux_file_context_verify](https://linux.die.net/man/3/selinux_file_context_verify)** (3), **[selinux_lsetfilecon_default](https://linux.die.net/man/3/selinux_lsetfilecon_default)** (3), **[set_matchpathcon_printf](https://linux.die.net/man/3/set_matchpathcon_printf)** (3)