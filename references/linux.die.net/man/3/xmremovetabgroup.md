---
title: xmremovetabgroup(3) - Linux man page
source: "https://linux.die.net/man/3/xmremovetabgroup"
---

# xmremovetabgroup(3) - Linux man page

## Name

**XmRemoveTabGroup** - A function that removes a tab group

## Synopsis

```
#include <Xm/Xm.h>
 void XmRemoveTabGroup (
 Widget tab_group );
```

## Description

This function is obsolete and its behavior is replaced by setting **XmNnavigationType** to **XmNONE** . **XmRemoveTabGroup** removes a widget from the list of tab groups associated with a particular widget hierarchy and sets the widget's **XmNnavigationType** to **XmNONE** .

*tab_group*

Specifies the widget ID

## Related

**[xmaddtabgroup](https://linux.die.net/man/3/xmaddtabgroup)** (3), **[xmmanager](https://linux.die.net/man/3/xmmanager)** (3), and **[xmprimitive](https://linux.die.net/man/3/xmprimitive)** (3).