---
title: "mmap2(2): map files/devices into memory - Linux man page"
source: "https://linux.die.net/man/2/mmap2"
---

# mmap2(2) - Linux man page

## Name

mmap2 - map files or devices into memory

## Synopsis

```
#include <sys/mman.h>
void *mmap2(void *addr, size_t length, int prot,             int flags,
int fd, off_t pgoffset);
```

## Description

This is probably not the system call you are interested; instead, see ***[mmap](https://linux.die.net/man/2/mmap)** (2)* , which describes the glibc wrapper function that invokes this system call.

The **mmap2** () system call provides the same interface as ***[mmap](https://linux.die.net/man/2/mmap)** (2)* , except that the final argument specifies the offset into the file in 4096-byte units (instead of bytes, as is done by ***[mmap](https://linux.die.net/man/2/mmap)** (2)* ). This enables applications that use a 32-bit *off_t* to map large files (up to 2^44 bytes).

## Return Value

On success, **mmap2** () returns a pointer to the mapped area. On error -1 is returned and *errno* is set appropriately.

## Errors

**EFAULT**
: Problem with getting the data from user space.

**EINVAL**
: (Various platforms where the page size is not 4096 bytes.) *offset* * 4096 is not a multiple of the system page size.

**mmap2** () can also return any of the errors described in ***[mmap](https://linux.die.net/man/2/mmap)** (2)* .

## Versions

**mmap2** () is available since Linux 2.3.31.

## Conforming to

This system call is Linux-specific.

## Notes

Nowadays, the glibc **mmap** () wrapper function invokes this system call rather than the ***[mmap](https://linux.die.net/man/2/mmap)** (2)* system call.

On ia64, the unit for *offset* is actually the system page size, rather than 4096 bytes.

## See Also

***[getpagesize](https://linux.die.net/man/2/getpagesize)** (2)* , ***[mmap](https://linux.die.net/man/2/mmap)** (2)* , ***[mremap](https://linux.die.net/man/2/mremap)** (2)* , ***[msync](https://linux.die.net/man/2/msync)** (2)* , ***[shm_open](https://linux.die.net/man/3/shm_open)** (3)*

## Referenced By

**[remap_file_pages](https://linux.die.net/man/2/remap_file_pages)** (2)