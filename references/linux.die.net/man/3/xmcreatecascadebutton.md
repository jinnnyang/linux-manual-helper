---
title: xmcreatecascadebutton(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreatecascadebutton"
---

# xmcreatecascadebutton(3) - Linux man page

## Name

**XmCreateCascadeButton** - The CascadeButton widget creation function

## Synopsis

```
#include <Xm/CascadeB.h>
 Widget XmCreateCascadeButton (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreateCascadeButton** creates an instance of a CascadeButton widget and returns the associated widget ID.

*parent*

Specifies the parent widget ID. The parent must be a RowColumn widget.

*name*

Specifies the name of the created widget

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of CascadeButton and its associated resources, see **[xmcascadebutton](https://linux.die.net/man/3/xmcascadebutton)** (3).

## Return

Returns the CascadeButton widget ID.

## Related

**[xmcascadebutton](https://linux.die.net/man/3/xmcascadebutton)** (3).

## Referenced By

**[xmvacreatemanagedcascadebutton](https://linux.die.net/man/3/xmvacreatemanagedcascadebutton)** (3)