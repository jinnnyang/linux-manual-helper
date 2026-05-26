---
title: malloc_trim(3) - Linux man page
source: "https://linux.die.net/man/3/malloc_trim"
---

# malloc_trim(3) - Linux man page

## Name

malloc_trim - release free memory from the top of the heap

## Synopsis

**#include <[malloc.h](https://linux.die.net/include/malloc.h)>**

**void malloc_trim(size_t** *pad* **);**

## Description

The **malloc_trim** () function attempts to release free memory at the top of the heap (by calling ***[sbrk](https://linux.die.net/man/2/sbrk)** (2)* with a suitable argument).

The *pad* argument specifies the amount of free space to leave untrimmed at the top of the heap. If this argument is 0, only the minimum amount of memory is maintained at the top of the heap (i.e., one page or less). A nonzero argument can be used to maintain some trailing space at the top of the heap in order to allow future allocations to be made without having to extend the heap with ***[sbrk](https://linux.die.net/man/2/sbrk)** (2)* .

## Return Value

The **malloc_trim** () function returns 1 if memory was actually released back to the system, or 0 if it was not possible to release any memory.

## Errors

No errors are defined.

## Conforming to

This function is a GNU extension.

## Notes

This function is automatically called by ***[free](https://linux.die.net/man/3/free)** (3)* in certain circumstances; see the discussion of **M_TOP_PAD** and **M_TRIM_THRESHOLD** in ***[mallopt](https://linux.die.net/man/3/mallopt)** (3)* .

This function cannot release free memory located at places other than the top of the heap.

This function releases only memory in the main arena.

## See Also

***[sbrk](https://linux.die.net/man/2/sbrk)** (2)* , ***[malloc](https://linux.die.net/man/3/malloc)** (3)* , ***[mallopt](https://linux.die.net/man/3/mallopt)** (3)*

## Referenced By

**[mallinfo](https://linux.die.net/man/3/mallinfo)** (3)