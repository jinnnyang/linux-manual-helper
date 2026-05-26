---
title: "getpagesize(2): memory page size - Linux man page"
source: "https://linux.die.net/man/2/getpagesize"
---

# getpagesize(2) - Linux man page

## Name

getpagesize - get memory page size

## Synopsis

**#include <[unistd.h](https://linux.die.net/include/unistd.h)>**

**int getpagesize(void);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**getpagesize** ():
: Since glibc 2.12:
: 
  ```
  _BSD_SOURCE ||
      !(_POSIX_C_SOURCE >= 200112L || _XOPEN_SOURCE >= 600)
  ```
  
  Before glibc 2.12:  
  _BSD_SOURCE || _XOPEN_SOURCE >= 500 || _XOPEN_SOURCE && _XOPEN_SOURCE_EXTENDED

## Description

The function **getpagesize** () returns the number of bytes in a memory page, where "page" is a fixed-length block, the unit for memory allocation and file mapping performed by **[mmap](https://linux.die.net/man/2/mmap)** (2).

## Conforming To

SVr4, 4.4BSD, SUSv2. In SUSv2 the **getpagesize** () call is labeled LEGACY, and in POSIX.1-2001 it has been dropped; HP-UX does not have this call.

## Notes

Portable applications should employ *sysconf(_SC_PAGESIZE)* instead of **getpagesize** ():

: 
  ```
  #include <unistd.h>
  long sz = sysconf(_SC_PAGESIZE);
  ```

(Most systems allow the synonym **_SC_PAGE_SIZE** for **_SC_PAGESIZE** .)

Whether **getpagesize** () is present as a Linux system call depends on the architecture. If it is, it returns the kernel symbol **PAGE_SIZE** , whose value depends on the architecture and machine model. Generally, one uses binaries that are dependent on the architecture but not on the machine model, in order to have a single binary distribution per architecture. This means that a user program should not find **PAGE_SIZE** at compile time from a header file, but use an actual system call, at least for those architectures (like sun4) where this dependency exists. Here libc4, libc5, glibc 2.0 fail because their **getpagesize** () returns a statically derived value, and does not use a system call. Things are OK in glibc 2.1.

## See Also

**[mmap](https://linux.die.net/man/2/mmap)** (2), **[sysconf](https://linux.die.net/man/3/sysconf)** (3)

## Referenced By

**[mmap2](https://linux.die.net/man/2/mmap2)** (2), **[mremap](https://linux.die.net/man/2/mremap)** (2), **[numa](https://linux.die.net/man/3/numa)** (3), **[pagesize](https://linux.die.net/man/1/pagesize)** (1), **[posix_memalign](https://linux.die.net/man/3/posix_memalign)** (3), **[remap_file_pages](https://linux.die.net/man/2/remap_file_pages)** (2)