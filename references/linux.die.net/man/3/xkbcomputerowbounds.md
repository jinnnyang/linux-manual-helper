---
title: xkbcomputerowbounds(3) - Linux man page
source: "https://linux.die.net/man/3/xkbcomputerowbounds"
---

# xkbcomputerowbounds(3) - Linux man page

## Name

XkbComputeRowBounds - Update the bounding box of a row

## Synopsis

**Bool XkbComputeRowBounds (XkbGeometryPtr** *geom* **, XkbSectionPtr** *section* **, XkbRowPtr** *row* **);**

## Arguments

*- geom*

geometry that contains the section
*- section*
: section that contains the row

*- row*

row to be examined and updated

## Description

*XkbComputeRowBounds* checks the bounds of all keys in the *row* and updates the bounding box of the row if necessary. *XkbComputeRowBounds* returns False if any of the arguments is NULL; otherwise, it returns True.

## Referenced By

**[xkbcomputeshapebounds](https://linux.die.net/man/3/xkbcomputeshapebounds)** (3)