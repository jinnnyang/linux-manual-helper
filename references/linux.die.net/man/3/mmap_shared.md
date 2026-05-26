---
title: mmap_shared(3) - Linux man page
source: "https://linux.die.net/man/3/mmap_shared"
---

# mmap_shared(3) - Linux man page

## Name

mmap_shared - memory map a file for reading and writing

## Syntax

**#include <mmap.h>**

char* **mmap_shared** (const char* *filename* ,size_t* *filesize* );

## Description

mmap_shared opens *filename* for reading and writing, maps the whole file into memory, closes the file, writes the length of the file to *filesize* and returns a pointer to the mapped file.

The file is mapped shared. Changes done to the mapped region are written to disk and are visible to other processes reading from the file or mapping the same file into memory.

The file is unmapped by the operating system if the process terminates. It can also be manually unmapped by calling **munmap** from <[sys/mman.h](https://linux.die.net/include/sys/mman.h)>.

To write changes to disk immediately, you can use msync from <[sys/mman.h](https://linux.die.net/include/sys/mman.h)>.

If the file could not be opened or mapped, (void*)0 is returned.

## See Also

***[munmap](https://linux.die.net/man/2/munmap)** (2)* , ***[msync](https://linux.die.net/man/2/msync)** (2)*