---
title: xmsimplespinboxadditem(3) - Linux man page
source: "https://linux.die.net/man/3/xmsimplespinboxadditem"
---

# xmsimplespinboxadditem(3) - Linux man page

## Name

**XmSimpleSpinBoxAddItem** - add an item to the XmSimpleSpinBox

## Synopsis

```
#include <Xm/SSpinB.h>
 void XmSimpleSpinBoxAddItem (
 Widget w ,
 XmString item ,
 int pos );
```

## Description

The **XmSimpleSpinBoxAddItem** function adds the given item to the XmSimpleSpinBox at the given position.

The *w* argument specifies the widget ID.

The *item* argument specifies the **XmString** for the new item.

The *pos* argument specifies the position of the new item.

## Return Value

The **XmSimpleSpinBoxAddItem** function returns no value.

## See Also

**[xmsimplespinbox](https://linux.die.net/man/3/xmsimplespinbox)** (3),

**[xmsimplespinboxdeletepos](https://linux.die.net/man/3/xmsimplespinboxdeletepos)** (3), **[xmsimplespinboxsetitem](https://linux.die.net/man/3/xmsimplespinboxsetitem)** (3).