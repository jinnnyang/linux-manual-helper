---
title: fsync(2) - Linux man page
source: "https://linux.die.net/man/2/fsync"
---

# fsync(2) - Linux man page

## Name

fsync, fdatasync - synchronize a file's in-core state with storage device

## Synopsis

**#include <[unistd.h](https://linux.die.net/include/unistd.h)>**

**int fsync(int** *fd* **);**

**int fdatasync(int** *fd* **);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**fsync** (): _BSD_SOURCE || _XOPEN_SOURCE  
|| /* since glibc 2.8: */ _POSIX_C_SOURCE >= 200112L **  
fdatasync** (): _POSIX_C_SOURCE >= 199309L || _XOPEN_SOURCE >= 500

## Description

**fsync** () transfers ("flushes") all modified in-core data of (i.e., modified buffer cache pages for) the file referred to by the file descriptor *fd* to the disk device (or other permanent storage device) so that all changed information can be retrieved even after the system crashed or was rebooted. This includes writing through or flushing a disk cache if present. The call blocks until the device reports that the transfer has completed. It also flushes metadata information associated with the file (see **[stat](https://linux.die.net/man/2/stat)** (2)).

Calling **fsync** () does not necessarily ensure that the entry in the directory containing the file has also reached disk. For that an explicit **fsync** () on a file descriptor for the directory is also needed.

**fdatasync** () is similar to **fsync** (), but does not flush modified metadata unless that metadata is needed in order to allow a subsequent data retrieval to be correctly handled. For example, changes to *st_atime* or *st_mtime* (respectively, time of last access and time of last modification; see **[stat](https://linux.die.net/man/2/stat)** (2)) do not require flushing because they are not necessary for a subsequent data read to be handled correctly. On the other hand, a change to the file size ( *st_size* , as made by say **[ftruncate](https://linux.die.net/man/2/ftruncate)** (2)), would require a metadata flush.

The aim of **fdatasync** () is to reduce disk activity for applications that do not require all metadata to be synchronized with the disk.

## Return Value

On success, these system calls return zero. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EBADF**

*fd* is not a valid open file descriptor.

**EIO**

An error occurred during synchronization.
**EROFS** , **EINVAL**
: *fd* is bound to a special file which does not support synchronization.

## Conforming To

4.3BSD, POSIX.1-2001.

## Availability

On POSIX systems on which **fdatasync** () is available, **_POSIX_SYNCHRONIZED_IO** is defined in *<[unistd.h](https://linux.die.net/include/unistd.h)>* to a value greater than 0. (See also **[sysconf](https://linux.die.net/man/3/sysconf)** (3).)

## Notes

On some UNIX systems (but not Linux), *fd* must be a *writable* file descriptor.

In Linux 2.2 and earlier, **fdatasync** () is equivalent to **fsync** (), and so has no performance advantage.

The **fsync** () implementations in older kernels and lesser used filesystems does not know how to flush disk caches. In these cases disk caches need to be disabled using **[hdparm](https://linux.die.net/man/8/hdparm)** (8) or **[sdparm](https://linux.die.net/man/8/sdparm)** (8) to guarantee safe operation.

## See Also

**[bdflush](https://linux.die.net/man/2/bdflush)** (2), **[open](https://linux.die.net/man/2/open)** (2), **[sync](https://linux.die.net/man/2/sync)** (2), **[sync_file_range](https://linux.die.net/man/2/sync_file_range)** (2), **[hdparm](https://linux.die.net/man/8/hdparm)** (8), **[mount](https://linux.die.net/man/8/mount)** (8), **[sync](https://linux.die.net/man/8/sync)** (8), **update** (8)

## Referenced By

**[aio](https://linux.die.net/man/7/aio)** (7), **[aio_error](https://linux.die.net/man/3/aio_error)** (3), **[aio_fsync](https://linux.die.net/man/3/aio_fsync)** (3), **[aio_return](https://linux.die.net/man/3/aio_return)** (3), **[beanstalkd](https://linux.die.net/man/1/beanstalkd)** (1), **[close](https://linux.die.net/man/2/close)** (2), **[clubufflush](https://linux.die.net/man/8/clubufflush)** (8), **[dbopen](https://linux.die.net/man/3/dbopen)** (3), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_fsync](https://linux.die.net/man/3/explain_fsync)** (3), **[explain_fsync_or_die](https://linux.die.net/man/3/explain_fsync_or_die)** (3), **[fclose](https://linux.die.net/man/3/fclose)** (3), **[fflush](https://linux.die.net/man/3/fflush)** (3), **[fio](https://linux.die.net/man/1/fio)** (1), **[posix_fadvise](https://linux.die.net/man/2/posix_fadvise)** (2), **[star](https://linux.die.net/man/1/star)** (1), **[wipe](https://linux.die.net/man/1/wipe)** (1), **[write](https://linux.die.net/man/2/write)** (2), **[xfs_io](https://linux.die.net/man/8/xfs_io)** (8)