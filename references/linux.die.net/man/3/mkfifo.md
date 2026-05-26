---
title: "mkfifo(3): make FIFO special file - Linux man page"
source: "https://linux.die.net/man/3/mkfifo"
---

# mkfifo(3) - Linux man page

## Name

mkfifo - make a FIFO special file (a named pipe)

## Synopsis

```
#include <sys/types.h>#include <sys/stat.h>
int mkfifo(const char *pathname, mode_t mode);
```

## Description

**mkfifo** () makes a FIFO special file with name *pathname* . *mode* specifies the FIFO's permissions. It is modified by the process's **umask** in the usual way: the permissions of the created file are **(** *mode* **& ~umask)** .

A FIFO special file is similar to a pipe, except that it is created in a different way. Instead of being an anonymous communications channel, a FIFO special file is entered into the file system by calling **mkfifo** ().

Once you have created a FIFO special file in this way, any process can open it for reading or writing, in the same way as an ordinary file. However, it has to be open at both ends simultaneously before you can proceed to do any input or output operations on it. Opening a FIFO for reading normally blocks until some other process opens the same FIFO for writing, and vice versa. See ***[fifo](https://linux.die.net/man/7/fifo)** (7)* for nonblocking handling of FIFO special files.

## Return Value

On success **mkfifo** () returns 0. In the case of an error, -1 is returned (in which case, *errno* is set appropriately).

## Errors

**EACCES**
: One of the directories in *pathname* did not allow search (execute) permission.

**EDQUOT**
: The user's quota of disk blocks or inodes on the file system has been exhausted.

**EEXIST**
: *pathname* already exists. This includes the case where *pathname* is a symbolic link, dangling or not.

**ENAMETOOLONG**
: Either the total length of *pathname* is greater than **PATH_MAX** , or an individual filename component has a length greater than **NAME_MAX** . In the GNU system, there is no imposed limit on overall filename length, but some file systems may place limits on the length of a component.

**ENOENT**
: A directory component in *pathname* does not exist or is a dangling symbolic link.

**ENOSPC**
: The directory or file system has no room for the new file.

**ENOTDIR**
: A component used as a directory in *pathname* is not, in fact, a directory.

**EROFS**
: *pathname* refers to a read-only file system.

## Conforming to

POSIX.1-2001.

## See Also

***[mkfifo](https://linux.die.net/man/1/mkfifo)** (1)* , ***[close](https://linux.die.net/man/2/close)** (2)* , ***[open](https://linux.die.net/man/2/open)** (2)* , ***[read](https://linux.die.net/man/2/read)** (2)* , ***[stat](https://linux.die.net/man/2/stat)** (2)* , ***[umask](https://linux.die.net/man/2/umask)** (2)* , ***[write](https://linux.die.net/man/2/write)** (2)* , ***[mkfifoat](https://linux.die.net/man/3/mkfifoat)** (3)* , ***[fifo](https://linux.die.net/man/7/fifo)** (7)*

## Referenced By

**[fifo](https://linux.die.net/man/4/fifo)** (4), **[mknod](https://linux.die.net/man/2/mknod)** (2), **[pipe](https://linux.die.net/man/7/pipe)** (7), **[remove](https://linux.die.net/man/3/remove)** (3), **[unlink](https://linux.die.net/man/2/unlink)** (2)