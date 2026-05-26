---
title: xmgrabshell(3) - Linux man page
source: "https://linux.die.net/man/3/xmgrabshell"
---

# xmgrabshell(3) - Linux man page

## Name

XmGrabShell - Motif-compatible popup shell widget which grabs the keyboard and pointer

## Synopsis

**#include <Xm/GrabShell.h>**

**XmGrabShell**

**XmCreateGrabShell**

## Description

XmGrabShell

## X Resources

|                       |                       |                     |         |        |
|-----------------------|-----------------------|---------------------|---------|--------|
| Name                  | Class                 | Type                | Default | Access |
|                       |                       |                     |         |        |
| XmNbottomShadowColor  | XmCBottomShadowColor  | Pixel               | NULL    | CSG    |
| XmNbottomShadowPixmap | XmCBottomShadowPixmap | BottomShadowPixmap  | NULL    | CSG    |
| XmNgrabStyle          | XmCGrabStyle          | Int                 | 1       | CSG    |
| XmNoverrideRedirect   | XmCOverrideRedirect   | Boolean             | NULL    | CSG    |
| XmNownerEvents        | XmCOwnerEvents        | Boolean             | NULL    | CSG    |
| XmNsaveUnder          | XmCSaveUnder          | Boolean             | NULL    | CSG    |
| XmNshadowThickness    | XmCShadowThickness    | HorizontalDimension | NULL    | CSG    |
| XmNtopShadowColor     | XmCTopShadowColor     | Pixel               | NULL    | CSG    |
| XmNtopShadowPixmap    | XmCTopShadowPixmap    | TopShadowPixmap     | NULL    | CSG    |

**XmNbottomShadowColor**

**XmNbottomShadowPixmap**

**XmNgrabStyle**

**XmNoverrideRedirect**

**XmNownerEvents**

**XmNsaveUnder**

**XmNshadowThickness**

**XmNtopShadowColor**

**XmNtopShadowPixmap**

## Class Hierarchy

***[object](https://linux.die.net/man/3/object)** (3) **[rect](https://linux.die.net/man/3/rect)** (3) **[unnamedobj](https://linux.die.net/man/3/unnamedobj)** (3) **[core](https://linux.die.net/man/3/core)** (3) **[composite](https://linux.die.net/man/3/composite)** (3) **[shell](https://linux.die.net/man/3/shell)** (3) **[wmshell](https://linux.die.net/man/3/wmshell)** (3) **[vendorshell](https://linux.die.net/man/3/vendorshell)** (3) **XmGrabShell** (3)*

## Callbacks

## Convenience Functions

## See Also

## Referenced By

**[lesstif](https://linux.die.net/man/1/lesstif)** (1)