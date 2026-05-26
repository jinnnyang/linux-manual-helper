---
title: "statvfs(2): file system statistics - Linux man page"
source: "https://linux.die.net/man/2/statvfs"
---

# statvfs(2) - Linux man page

## Name

statvfs, fstatvfs - get file system statistics

## Synopsis

**#include <[sys/statvfs.h](https://linux.die.net/include/sys/statvfs.h)>**

**int statvfs(const char *** *path* **, struct statvfs *** *buf* **);  
int fstatvfs(int** *fd* **, struct statvfs *** *buf* **);**

## Description

The function **statvfs** () returns information about a mounted file system. *path* is the pathname of any file within the mounted file system. *buf* is a pointer to a *statvfs* structure defined approximately as follows:

: 
  ```
  struct statvfs {
      unsigned long  f_bsize;    /* file system block size */
      unsigned long  f_frsize;   /* fragment size */
      fsblkcnt_t     f_blocks;   /* size of fs in f_frsize units */
      fsblkcnt_t     f_bfree;    /* # free blocks */
      fsblkcnt_t     f_bavail;   /* # free blocks for unprivileged users */
      fsfilcnt_t     f_files;    /* # inodes */
      fsfilcnt_t     f_ffree;    /* # free inodes */
      fsfilcnt_t     f_favail;   /* # free inodes for unprivileged users */
      unsigned long  f_fsid;     /* file system ID */
      unsigned long  f_flag;     /* mount flags */
      unsigned long  f_namemax;  /* maximum filename length */
  };
  ```

Here the types *fsblkcnt_t* and *fsfilcnt_t* are defined in *<[sys/types.h](https://linux.die.net/include/sys/types.h)>* . Both used to be *unsigned long* .

The field *f_flag* is a bit mask (of mount flags, see **[mount](https://linux.die.net/man/8/mount)** (8)). Bits defined by POSIX are
**ST_RDONLY**
: Read-only file system.

**ST_NOSUID**
: Set-user-ID/set-group-ID bits are ignored by **[exec](https://linux.die.net/man/3/exec)** (3).

It is unspecified whether all members of the returned struct have meaningful values on all file systems.

**fstatvfs** () returns the same information about an open file referenced by descriptor *fd* .

## Return Value

On success, zero is returned. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EACCES**

( **statvfs** ()) Search permission is denied for a component of the path prefix of *path* . (See also **[path_resolution](https://linux.die.net/man/7/path_resolution)** (7).)

**EBADF**

( **fstatvfs** ()) *fd* is not a valid open file descriptor.

**EFAULT**

*Buf* or *path* points to an invalid address.

**EINTR**

This call was interrupted by a signal.

**EIO**

An I/O error occurred while reading from the file system.

**ELOOP**

( **statvfs** ()) Too many symbolic links were encountered in translating *path* .
**ENAMETOOLONG**
: ( **statvfs** ()) *path* is too long.

**ENOENT**

( **statvfs** ()) The file referred to by *path* does not exist.

**ENOMEM**

Insufficient kernel memory was available.

**ENOSYS**

The file system does not support this call.
**ENOTDIR**
: ( **statvfs** ()) A component of the path prefix of *path* is not a directory.

**EOVERFLOW**
: Some values were too large to be represented in the returned struct.

## Conforming To

POSIX.1-2001.

## Notes

The Linux kernel has system calls **[statfs](https://linux.die.net/man/2/statfs)** (2) and **[fstatfs](https://linux.die.net/man/2/fstatfs)** (2) to support this library call.

The current glibc implementations of

```
pathconf(path, _PC_REC_XFER_ALIGN);
pathconf(path, _PC_ALLOC_SIZE_MIN);
pathconf(path, _PC_REC_MIN_XFER_SIZE);
```

respectively use the *f_frsize* , *f_frsize* , and *f_bsize* fields of the return value of *statvfs(path,buf)* .

## See Also

**[statfs](https://linux.die.net/man/2/statfs)** (2)

## Referenced By

**[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_statvfs](https://linux.die.net/man/3/explain_statvfs)** (3), **[explain_statvfs_or_die](https://linux.die.net/man/3/explain_statvfs_or_die)** (3), **[guestfish](https://linux.die.net/man/1/guestfish)** (1), **[guestfs](https://linux.die.net/man/3/guestfs)** (3), **[libssh2_sftp_statvfs](https://linux.die.net/man/3/libssh2_sftp_statvfs)** (3), **[mi](https://linux.die.net/man/1/mi)** (1), **[openconnect](https://linux.die.net/man/8/openconnect)** (8)