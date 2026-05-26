---
title: "remove(3): remove file/directory - Linux man page"
source: "https://linux.die.net/man/3/remove"
---

# remove(3) - Linux man page

## Name

remove - remove a file or directory

## Synopsis

**#include <[stdio.h](https://linux.die.net/include/stdio.h)>**

**int remove(const char *** *pathname* **);**

## Description

**remove** () deletes a name from the file system. It calls ***[unlink](https://linux.die.net/man/2/unlink)** (2)* for files, and ***[rmdir](https://linux.die.net/man/2/rmdir)** (2)* for directories.

If the removed name was the last link to a file and no processes have the file open, the file is deleted and the space it was using is made available for reuse.

If the name was the last link to a file, but any processes still have the file open, the file will remain in existence until the last file descriptor referring to it is closed.

If the name referred to a symbolic link, the link is removed.

If the name referred to a socket, FIFO, or device, the name is removed, but processes which have the object open may continue to use it.

## Return Value

On success, zero is returned. On error, -1 is returned, and *errno* is set appropriately.

## Errors

The errors that occur are those for ***[unlink](https://linux.die.net/man/2/unlink)** (2)* and ***[rmdir](https://linux.die.net/man/2/rmdir)** (2)* .

## Conforming to

C89, C99, 4.3BSD, POSIX.1-2001.

## Notes

Under libc4 and libc5, **remove** () was an alias for ***[unlink](https://linux.die.net/man/2/unlink)** (2)* (and hence would not remove directories).

## Bugs

Infelicities in the protocol underlying NFS can cause the unexpected disappearance of files which are still being used.

## See Also

***[rm](https://linux.die.net/man/1/rm)** (1)* , ***[unlink](https://linux.die.net/man/1/unlink)** (1)* , ***[link](https://linux.die.net/man/2/link)** (2)* , ***[mknod](https://linux.die.net/man/2/mknod)** (2)* , ***[open](https://linux.die.net/man/2/open)** (2)* , ***[rename](https://linux.die.net/man/2/rename)** (2)* , ***[rmdir](https://linux.die.net/man/2/rmdir)** (2)* , ***[unlink](https://linux.die.net/man/2/unlink)** (2)* , ***[mkfifo](https://linux.die.net/man/3/mkfifo)** (3)* , ***[symlink](https://linux.die.net/man/7/symlink)** (7)*

## Referenced By

**[bind](https://linux.die.net/man/2/bind)** (2)