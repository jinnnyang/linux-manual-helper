---
title: unlink(2) - Linux man page
source: "https://linux.die.net/man/2/unlink"
---

# unlink(2) - Linux man page

## Name

unlink - delete a name and possibly the file it refers to

## Synopsis

**#include <[unistd.h](https://linux.die.net/include/unistd.h)>**

**int unlink(const char *** *pathname* **);**

## Description

**unlink** () deletes a name from the file system. If that name was the last link to a file and no processes have the file open the file is deleted and the space it was using is made available for reuse.

If the name was the last link to a file but any processes still have the file open the file will remain in existence until the last file descriptor referring to it is closed.

If the name referred to a symbolic link the link is removed.

If the name referred to a socket, fifo or device the name for it is removed but processes which have the object open may continue to use it.

## Return Value

On success, zero is returned. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EACCES**
: Write access to the directory containing *pathname* is not allowed for the process's effective UID, or one of the directories in *pathname* did not allow search permission. (See also ***[path_resolution](https://linux.die.net/man/7/path_resolution)** (7)* .)

**EBUSY**
: The file *pathname* cannot be unlinked because it is being used by the system or another process; for example, it is a mount point or the NFS client software created it to represent an active but otherwise nameless inode ("NFS silly renamed").

**EFAULT**
: *pathname* points outside your accessible address space.

**EIO**
: An I/O error occurred.

**EISDIR**
: *pathname* refers to a directory. (This is the non-POSIX value returned by Linux since 2.1.132.)

**ELOOP**
: Too many symbolic links were encountered in translating *pathname* .

**ENAMETOOLONG**
: *pathname* was too long.

**ENOENT**
: A component in *pathname* does not exist or is a dangling symbolic link, or *pathname* is empty.

**ENOMEM**
: Insufficient kernel memory was available.

**ENOTDIR**
: A component used as a directory in *pathname* is not, in fact, a directory.

**EPERM**
: The system does not allow unlinking of directories, or unlinking of directories requires privileges that the calling process doesn't have. (This is the POSIX prescribed error return; as noted above, Linux returns **EISDIR** for this case.)

**EPERM** (Linux only)
: The file system does not allow unlinking of files.

**EPERM** or **EACCES**
: The directory containing *pathname* has the sticky bit ( **S_ISVTX** ) set and the process's effective UID is neither the UID of the file to be deleted nor that of the directory containing it, and the process is not privileged (Linux: does not have the **CAP_FOWNER** capability).

**EROFS**
: *pathname* refers to a file on a read-only file system.

## Conforming to

SVr4, 4.3BSD, POSIX.1-2001.

## Bugs

Infelicities in the protocol underlying NFS can cause the unexpected disappearance of files which are still being used.

## See Also

***[rm](https://linux.die.net/man/1/rm)** (1)* , ***[chmod](https://linux.die.net/man/2/chmod)** (2)* , ***[link](https://linux.die.net/man/2/link)** (2)* , ***[mknod](https://linux.die.net/man/2/mknod)** (2)* , ***[open](https://linux.die.net/man/2/open)** (2)* , ***[rename](https://linux.die.net/man/2/rename)** (2)* , ***[rmdir](https://linux.die.net/man/2/rmdir)** (2)* , ***[unlinkat](https://linux.die.net/man/2/unlinkat)** (2)* , ***[mkfifo](https://linux.die.net/man/3/mkfifo)** (3)* , ***[remove](https://linux.die.net/man/3/remove)** (3)* , ***[path_resolution](https://linux.die.net/man/7/path_resolution)** (7)* , ***[symlink](https://linux.die.net/man/7/symlink)** (7)*

## Referenced By

**[bind](https://linux.die.net/man/2/bind)** (2), **[close](https://linux.die.net/man/2/close)** (2), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_lca2010](https://linux.die.net/man/1/explain_lca2010)** (1), **[explain_unlink](https://linux.die.net/man/3/explain_unlink)** (3), **[explain_unlink_or_die](https://linux.die.net/man/3/explain_unlink_or_die)** (3), **[fastrm](https://linux.die.net/man/1/fastrm)** (1), **[getcwd](https://linux.die.net/man/2/getcwd)** (2), **[lam_rfposix](https://linux.die.net/man/2/lam_rfposix)** (2), **[lsof](https://linux.die.net/man/8/lsof)** (8), **[mkdir](https://linux.die.net/man/2/mkdir)** (2), **[nfslogsum](https://linux.die.net/man/8/nfslogsum)** (8), **[pidfile](https://linux.die.net/man/3/pidfile)** (3), **[rpc_soc](https://linux.die.net/man/3/rpc_soc)** (3), **[shm_open](https://linux.die.net/man/3/shm_open)** (3), **[star](https://linux.die.net/man/1/star)** (1), **[symlink](https://linux.die.net/man/2/symlink)** (2), **[unix](https://linux.die.net/man/7/unix)** (7), **[unlink](https://linux.die.net/man/1/unlink)** (1), **[zshmodules](https://linux.die.net/man/1/zshmodules)** (1)