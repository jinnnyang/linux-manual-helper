---
title: xmgettabgroup(3) - Linux man page
source: "https://linux.die.net/man/3/xmgettabgroup"
---

# xmgettabgroup(3) - Linux man page

## Name

**XmGetTabGroup** - Returns the widget ID of a tab group

## Synopsis

```
#include <Xm/Xm.h>
 Widget XmGetTabGroup (
 Widget widget );
```

## Description

**XmGetTabGroup** returns the widget ID of the tab group that contains the specified widget.

*widget*

Specifies a widget ID within a tab group

## Return

Returns the widget ID of a tab group or shell, determined as follows:

: 
  • If *widget* is a tab group or shell, returns *widget*
  
  • If neither *widget* nor any ancestor up to the nearest shell is a tab group, returns the nearest ancestor of *widget* that is a shell
  
  • Otherwise, returns the nearest ancestor of *widget* that is a tab group

## Related

**[xmaddtabgroup](https://linux.die.net/man/3/xmaddtabgroup)** (3), **[xmmanager](https://linux.die.net/man/3/xmmanager)** (3), and **[xmprimitive](https://linux.die.net/man/3/xmprimitive)** (3).