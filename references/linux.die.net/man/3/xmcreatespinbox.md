---
title: "xmcreatespinbox(3): SpinBox creation function - Linux man page"
source: "https://linux.die.net/man/3/xmcreatespinbox"
---

# xmcreatespinbox(3) - Linux man page

## Name

**XmCreateSpinBox** - The SpinBox creation function

## Synopsis

```
#include <Xm/SpinB.h>
( void )
```

## Description

**XmCreateSpinBox** creates a SpinBox widget.

This function creates a SpinBox with two arrows, but without any traversable children (choices to spin). The application can create text children to go with this parent SpinBox using **XmCreateTextField** or **XmCreateText** .

*parent*

Specifies the parent widget ID

*name*

Specifies the name of the created widget

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of SpinBox and its associated resources, see **[xmspinbox](https://linux.die.net/man/3/xmspinbox)** (3).

## Return

Returns the SpinBox widget ID.

## Related

**[xmspinbox](https://linux.die.net/man/3/xmspinbox)** (3)

## Referenced By

**[xmsimplespinbox](https://linux.die.net/man/3/xmsimplespinbox)** (3), **[xmspinboxvalidateposition](https://linux.die.net/man/3/xmspinboxvalidateposition)** (3), **[xmvacreatemanagedspinbox](https://linux.die.net/man/3/xmvacreatemanagedspinbox)** (3)