---
title: getpagesizes(3) - Linux man page
source: "https://linux.die.net/man/3/getpagesizes"
---

# getpagesizes(3) - Linux man page

## Name

getpagesizes - Get the system supported huge page sizes

## Synopsis

**#include <hugetlbfs.h>**

int getpagesizes(long pagesizes[], int n_elem);

## Description

The getpagesizes() function returns either the number of system supported page sizes or the sizes themselves. If **pagesizes** is NULL and **n_elem** is 0, then the number of pages the system supports is returned. Otherwise, **pagesizes** is filled with at most **n_elem** page sizes.

## Return Value

On success, either the number of page sizes supported by the system or the number of page sizes stored in **pagesizes** is returned. On failure, -1 is returned and errno is set appropriately.

## Errors

**ERRNO**
: **n_elem** is less than zero or **n_elem** is greater than zero and **pagesizes** is NULL.

Also see ***[opendir](https://linux.die.net/man/3/opendir)** (3)* for other possible values for errno. This error occurs when the sysfs directory exists but cannot be opened.

## Notes

This call will return all page sizes as reported by the kernel. Not all of these sizes may be usable by the programmer since mount points may not be available for the huge page sizes. To test whether a size will be usable by **libhugetlbfs** , hugetlbfs_find_path_for_size() can be called on a specific size to see if a mount point is configured.

## See Also

***[oprofile](https://linux.die.net/man/1/oprofile)** (1), **[opendir](https://linux.die.net/man/3/opendir)** (3), **[gethugepagesizes](https://linux.die.net/man/3/gethugepagesizes)** (3), **[libhugetlbfs](https://linux.die.net/man/7/libhugetlbfs)** (7)*

## Authors

libhugetlbfs was written by various people on the libhugetlbfs-devel mailing list.

## Referenced By

**[pagesize](https://linux.die.net/man/1/pagesize)** (1)