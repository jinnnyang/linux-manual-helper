---
title: xmcreatesimplespinbox(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreatesimplespinbox"
---

# xmcreatesimplespinbox(3) - Linux man page

## Name

**XmCreateSimpleSpinBox** - the SimpleSpinBox widget creation function

## Synopsis

```
#include <Xm/SSpinB.h>
 Widget XmCreateSimpleSpinBox (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

The **XmCreateSimpleSpinBox** function creates an instance of a SpinBox widget and returns the associated widget ID.

The *parent* argument specifies the parent widget ID.

The *name* argument specifies the name of the created widget.

The *arglist* argument specifies the argument list.

The *argcount* argument specifies the number of attribute/value pairs in the argument list.

## Return Value

Upon successful completion, the **XmCreateSimpleSpinBox** function returns the SimpleSpinBox widget ID.

## See Also

**[xmsimplespinbox](https://linux.die.net/man/3/xmsimplespinbox)** (3).

## Referenced By

**[xmvacreatemanagedsimplespinbox](https://linux.die.net/man/3/xmvacreatemanagedsimplespinbox)** (3)