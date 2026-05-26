---
title: "rmdir(2): delete directory - Linux man page"
source: "https://linux.die.net/man/2/rmdir"
---

# rmdir(2) - Linux man page

## Name

rmdir - delete a directory

## Synopsis

**#include <[unistd.h](https://linux.die.net/include/unistd.h)>**

**int rmdir(const char *** *pathname* **);**

## Description

**rmdir** () deletes a directory, which must be empty.

## Return Value

On success, zero is returned. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EACCES**
: Write access to the directory containing *pathname* was not allowed, or one of the directories in the path prefix of *pathname* did not allow search permission. (See also ***[path_resolution](https://linux.die.net/man/7/path_resolution)** (7)* .

**EBUSY**
: *pathname* is currently in use by the system or some process that prevents its removal. On Linux this means *pathname* is currently used as a mount point or is the root directory of the calling process.

**EFAULT**
: *pathname* points outside your accessible address space.

**EINVAL**
: *pathname* has *.* as last component.

**ELOOP**
: Too many symbolic links were encountered in resolving *pathname* .

**ENAMETOOLONG**
: *pathname* was too long.

**ENOENT**
: A directory component in *pathname* does not exist or is a dangling symbolic link.

**ENOMEM**
: Insufficient kernel memory was available.

**ENOTDIR**
: *pathname* , or a component used as a directory in *pathname* , is not, in fact, a directory.

**ENOTEMPTY**
: *pathname* contains entries other than *.* and *..* ; or, *pathname* has *..* as its final component. POSIX.1-2001 also allows **EEXIST** for this condition.

**EPERM**
: The directory containing *pathname* has the sticky bit ( **S_ISVTX** ) set and the process's effective user ID is neither the user ID of the file to be deleted nor that of the directory containing it, and the process is not privileged (Linux: does not have the **CAP_FOWNER** capability).

**EPERM**
: The file system containing *pathname* does not support the removal of directories.

**EROFS**
: *pathname* refers to a directory on a read-only file system.

## Conforming to

SVr4, 4.3BSD, POSIX.1-2001.

## Bugs

Infelicities in the protocol underlying NFS can cause the unexpected disappearance of directories which are still being used.

## See Also

***[rm](https://linux.die.net/man/1/rm)** (1)* , ***[rmdir](https://linux.die.net/man/1/rmdir)** (1)* , ***[chdir](https://linux.die.net/man/2/chdir)** (2)* , ***[chmod](https://linux.die.net/man/2/chmod)** (2)* , ***[mkdir](https://linux.die.net/man/2/mkdir)** (2)* , ***[rename](https://linux.die.net/man/2/rename)** (2)* , ***[unlink](https://linux.die.net/man/2/unlink)** (2)* , ***[unlinkat](https://linux.die.net/man/2/unlinkat)** (2)*

## Referenced By

**[cpuset](https://linux.die.net/man/7/cpuset)** (7), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_lca2010](https://linux.die.net/man/1/explain_lca2010)** (1), **[explain_rmdir](https://linux.die.net/man/3/explain_rmdir)** (3), **[explain_rmdir_or_die](https://linux.die.net/man/3/explain_rmdir_or_die)** (3), **[lam_rfposix](https://linux.die.net/man/2/lam_rfposix)** (2), **[nfslogsum](https://linux.die.net/man/8/nfslogsum)** (8), **[remove](https://linux.die.net/man/3/remove)** (3), **[symlink](https://linux.die.net/man/7/symlink)** (7), **[zshmodules](https://linux.die.net/man/1/zshmodules)** (1)