---
title: "msync(2): synchronize file with memory map - Linux man page"
source: "https://linux.die.net/man/2/msync"
---

# msync(2) - Linux man page

## Name

msync - synchronize a file with a memory map

## Synopsis

**#include <[sys/mman.h](https://linux.die.net/include/sys/mman.h)>**

**int msync(void *** *addr* **, size_t** *length* **, int** *flags* **);**

## Description

**msync** () flushes changes made to the in-core copy of a file that was mapped into memory using ***[mmap](https://linux.die.net/man/2/mmap)** (2)* back to disk. Without use of this call there is no guarantee that changes are written back before ***[munmap](https://linux.die.net/man/2/munmap)** (2)* is called. To be more precise, the part of the file that corresponds to the memory area starting at *addr* and having length *length* is updated.

The *flags* argument may have the bits **MS_ASYNC** , **MS_SYNC** , and **MS_INVALIDATE** set, but not both **MS_ASYNC** and **MS_SYNC** . **MS_ASYNC** specifies that an update be scheduled, but the call returns immediately. **MS_SYNC** asks for an update and waits for it to complete. **MS_INVALIDATE** asks to invalidate other mappings of the same file (so that they can be updated with the fresh values just written).

## Return Value

On success, zero is returned. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EBUSY**
: **MS_INVALIDATE** was specified in *flags* , and a memory lock exists for the specified address range.

**EINVAL**
: *addr* is not a multiple of PAGESIZE; or any bit other than **MS_ASYNC** | **MS_INVALIDATE** | **MS_SYNC** is set in *flags* ; or both **MS_SYNC** and **MS_ASYNC** are set in *flags* .

**ENOMEM**
: The indicated memory (or part of it) was not mapped.

## Conforming to

POSIX.1-2001.

This call was introduced in Linux 1.3.21, and then used **EFAULT** instead of **ENOMEM** . In Linux 2.4.19 this was changed to the POSIX value **ENOMEM** .

## Availability

On POSIX systems on which **msync** () is available, both **_POSIX_MAPPED_FILES** and **_POSIX_SYNCHRONIZED_IO** are defined in *<[unistd.h](https://linux.die.net/include/unistd.h)>* to a value greater than 0. (See also ***[sysconf](https://linux.die.net/man/3/sysconf)** (3)* .)

## See Also

***[mmap](https://linux.die.net/man/2/mmap)** (2)*

B.O. Gallmeister, POSIX.4, O'Reilly, pp. 128-129 and 389-391.

## Referenced By

**[madvise](https://linux.die.net/man/2/madvise)** (2), **[mmap2](https://linux.die.net/man/2/mmap2)** (2), **[mmap_shared](https://linux.die.net/man/3/mmap_shared)** (3), **[nfs](https://linux.die.net/man/5/nfs)** (5), **[remap_file_pages](https://linux.die.net/man/2/remap_file_pages)** (2), **[sync_file_range](https://linux.die.net/man/2/sync_file_range)** (2), **[vmtouch](https://linux.die.net/man/8/vmtouch)** (8), **[xfs_io](https://linux.die.net/man/8/xfs_io)** (8)