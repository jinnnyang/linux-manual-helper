---
title: "pagesize(1): Print supported system page sizes - Linux man page"
source: "https://linux.die.net/man/1/pagesize"
---

# pagesize(1) - Linux man page

## Name

pagesize - Print supported system page sizes

## Synopsis

**pagesize [options]**

## Description

The pagesize utility prints the page sizes of a page of memory in bytes, as returned by ***[getpagesizes](https://linux.die.net/man/3/getpagesizes)** (3)* . This is useful when creating portable shell scripts, configuring huge page pools with hugeadm or launching applications to use huge pages with hugectl.

If no parameters are specified, **pagesize** prints the system base page size as returned by **getpagesize()** . The following parameters affect what other pagesizes are displayed.

**--huge-only, -H**
: 
  Display all huge pages supported by the system as returned by **gethugepagesizes()** .

**--all, -a**
: 
  Display all page sizes supported by the system.

## See Also

***[oprofile](https://linux.die.net/man/1/oprofile)** (1), **[getpagesize](https://linux.die.net/man/2/getpagesize)** (2), **[getpagesizes](https://linux.die.net/man/3/getpagesizes)** (3), **[gethugepagesizes](https://linux.die.net/man/3/gethugepagesizes)** (3), **hugectl** (7), **hugeadm** (7), **[libhugetlbfs](https://linux.die.net/man/7/libhugetlbfs)** (7)*

## Authors

libhugetlbfs was written by various people on the libhugetlbfs-devel mailing list.

## Referenced By

**[hugeadm](https://linux.die.net/man/8/hugeadm)** (8)