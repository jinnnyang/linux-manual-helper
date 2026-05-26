---
title: xkbfreecomponentlist(3) - Linux man page
source: "https://linux.die.net/man/3/xkbfreecomponentlist"
---

# xkbfreecomponentlist(3) - Linux man page

## Name

XkbFreeComponentList - Free the structure returned by *XkbListComponents*

## Synopsis

**void XkbFreeComponentList (XkbComponentListPtr** *list* **);**

## Arguments

*- list*

pointer to XkbComponentListRec to free

## Description

When you are done using the structure returned by *XkbListComponents,* free it using *XkbFreeComponentList.*

## See Also

**[xkblistcomponents](https://linux.die.net/man/3/xkblistcomponents)** (3)