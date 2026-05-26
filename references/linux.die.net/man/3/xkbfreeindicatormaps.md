---
title: xkbfreeindicatormaps(3) - Linux man page
source: "https://linux.die.net/man/3/xkbfreeindicatormaps"
---

# xkbfreeindicatormaps(3) - Linux man page

## Name

XkbFreeIndicatorMaps - Frees memory used by the *indicators* member of an XkbDescRec structure

## Synopsis

**void XkbFreeIndicatorMaps (XkbDescPtr** *xkb* **);**

## Arguments

*- xkb*

keyboard description structure

## Description

If the *indicators* member of the keyboard description record pointed to by *xkb* is not NULL, *XkbFreeIndicatorMaps* frees the memory associated with the *indicators* member of *xkb.*

## Referenced By

**[xkbgetindicatormap](https://linux.die.net/man/3/xkbgetindicatormap)** (3)