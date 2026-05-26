---
title: malloc_usable_size(3) - Linux man page
source: "https://linux.die.net/man/3/malloc_usable_size"
---

# malloc_usable_size(3) - Linux man page

## Name

malloc_usable_size - obtain size of block of memory allocated from heap

## Synopsis

**#include <[malloc.h](https://linux.die.net/include/malloc.h)>**

**size_t malloc_usable_size (void *** *ptr* **);**

## Description

The **malloc_usable_size** () function returns the number of usable bytes in the block pointed to by *ptr* , a pointer to a block of memory allocated by ***[malloc](https://linux.die.net/man/3/malloc)** (3)* or a related function.

## Return Value

**malloc_usable_size** () returns the number of usable bytes in the block of allocated memory pointed to by *ptr* . If *ptr* is NULL, 0 is returned.

## Conforming to

This function is a GNU extension.

## Notes

The value returned by **malloc_usable_size** () may be greater than the requested size of the allocation because of alignment and minimum size constraints. Although the excess bytes can be overwritten by the application without ill effects, this is not good programming practice: the number of excess bytes in an allocation depends on the underlying implementation.

The main use of this function is for debugging and introspection.

## See Also

***[malloc](https://linux.die.net/man/3/malloc)** (3)*