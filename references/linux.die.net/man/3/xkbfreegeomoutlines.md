---
title: "xkbfreegeomoutlines(3): Free geometry outlines - Linux man page"
source: "https://linux.die.net/man/3/xkbfreegeomoutlines"
---

# xkbfreegeomoutlines(3) - Linux man page

## Name

XkbFreeGeomOutlines - Free geometry outlines

## Synopsis

**void XkbFreeGeomOutlines (XkbShapePtr** *shape* **, int** *first* **, int** *count* **, Bool** *free_all* **);**

## Arguments

*- shape*

: shape in which outlines should be freed

*- first*
: first outline to be freed

*- count*
: number of outlines to be freed

*- free_all*
: True => all outlines are freed

## Description

If *free_all* is True, all outlines are freed regardless of the value of *first* or *count.* Otherwise, *count* outlines are freed beginning with the one specified by *first.*

## Referenced By

**[xkballocgeomoutlines](https://linux.die.net/man/3/xkballocgeomoutlines)** (3)