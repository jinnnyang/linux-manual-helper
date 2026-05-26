---
title: "xfree(3): free client data - Linux man page"
source: "https://linux.die.net/man/3/xfree"
---

# xfree(3) - Linux man page

## Name

XFree - free client data

## Syntax

int XFree(void * *data* );

## Arguments

*data*

Specifies the data that are to be freed.

## Description

The *XFree* function is a general-purpose Xlib routine that frees the specified data. You must use it to free any objects that were allocated by Xlib, unless an alternate function is explicitly specified for the object. A NULL pointer cannot be passed to this function.

## See Also

*Xlib - C Language X Interface*

## Referenced By

**[imagebyteorder](https://linux.die.net/man/3/imagebyteorder)** (3), **[xallocclasshint](https://linux.die.net/man/3/xallocclasshint)** (3), **[xallociconsize](https://linux.die.net/man/3/xallociconsize)** (3), **[xallocsizehints](https://linux.die.net/man/3/xallocsizehints)** (3), **[xallocwmhints](https://linux.die.net/man/3/xallocwmhints)** (3), **[xchangekeyboardmapping](https://linux.die.net/man/3/xchangekeyboardmapping)** (3), **[xfree86-dga](https://linux.die.net/man/3/xfree86-dga)** (3), **[xgetwindowproperty](https://linux.die.net/man/3/xgetwindowproperty)** (3), **[xineramaqueryversion](https://linux.die.net/man/3/xineramaqueryversion)** (3), **[xinstallcolormap](https://linux.die.net/man/3/xinstallcolormap)** (3), **[xinternatom](https://linux.die.net/man/3/xinternatom)** (3), **[xquerytree](https://linux.die.net/man/3/xquerytree)** (3), **[xsetaccesscontrol](https://linux.die.net/man/3/xsetaccesscontrol)** (3), **[xsetwmcolormapwindows](https://linux.die.net/man/3/xsetwmcolormapwindows)** (3), **[xsetwmiconname](https://linux.die.net/man/3/xsetwmiconname)** (3), **[xsetwmname](https://linux.die.net/man/3/xsetwmname)** (3), **[xsetwmprotocols](https://linux.die.net/man/3/xsetwmprotocols)** (3), **[xstandardcolormap](https://linux.die.net/man/3/xstandardcolormap)** (3), **[xstorebytes](https://linux.die.net/man/3/xstorebytes)** (3), **[xstringlisttotextproperty](https://linux.die.net/man/3/xstringlisttotextproperty)** (3), **[xvcreateimage](https://linux.die.net/man/3/xvcreateimage)** (3), **[xvisualinfo](https://linux.die.net/man/3/xvisualinfo)** (3), **[xvlistimageformats](https://linux.die.net/man/3/xvlistimageformats)** (3), **[xvqueryportattributes](https://linux.die.net/man/3/xvqueryportattributes)** (3), **[xvshmputimage](https://linux.die.net/man/3/xvshmputimage)** (3)