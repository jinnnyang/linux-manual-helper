---
title: "xkbfreenames(3): Free symbolic names structures - Linux man page"
source: "https://linux.die.net/man/3/xkbfreenames"
---

# xkbfreenames(3) - Linux man page

## Name

XkbFreeNames - Free symbolic names structures

## Synopsis

**void XkbFreeNames (XkbDescPtr** *xkb* **, unsigned int** *which* **, Bool** *free_map* **);**

## Arguments

*- xkb*

keyboard description for which names are to be freed
*- which*
: mask of names components to be freed

*- free_map*
: True => XkbNamesRec structure itself should be freed

## Description

Do not free symbolic names structures directly using *free* or *XFree.* Use *XkbFreeNames* instead.

The *which* parameter is the bitwise inclusive OR of the valid names mask bits defined in Table 1.

Xkb provides several functions that work with symbolic names. Each of these functions uses a mask to specify individual fields of the structures described above. These masks and their relationships to the fields in a keyboard description are shown in Table 1.

:

## Referenced By

**[xkballocnames](https://linux.die.net/man/3/xkballocnames)** (3), **[xkbgetnames](https://linux.die.net/man/3/xkbgetnames)** (3)