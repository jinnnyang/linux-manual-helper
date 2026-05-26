---
title: xmsimplespinboxdeletepos(3) - Linux man page
source: "https://linux.die.net/man/3/xmsimplespinboxdeletepos"
---

# xmsimplespinboxdeletepos(3) - Linux man page

## Name

**XmSimpleSpinBoxDeletePos** - delete a XmSimpleSpinBox item

## Synopsis

```
#include <Xm/SpinB.h>
 void XmSimpleSpinBoxDeletePos (
 Widget w ,
 int pos );
```

## Description

The **XmSimpleSpinBoxDeletePos** function deletes a specified item from a XmSimpleSpinBox widget.

The *w* argument specifies the widget ID.

The *pos* argument specifies the position of the item to be deleted. A value of 1 means the first item in the list; zero means the last item.

## Return Value

The **XmSimpleSpinBoxDeletePos** function returns no value.

## See Also

**[xmsimplespinbox](https://linux.die.net/man/3/xmsimplespinbox)** (3),

**[xmsimplespinboxadditem](https://linux.die.net/man/3/xmsimplespinboxadditem)** (3), **[xmsimplespinboxsetitem](https://linux.die.net/man/3/xmsimplespinboxsetitem)** (3).