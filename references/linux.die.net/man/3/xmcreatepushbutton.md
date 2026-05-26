---
title: xmcreatepushbutton(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreatepushbutton"
---

# xmcreatepushbutton(3) - Linux man page

## Name

**XmCreatePushButton** - The PushButton widget creation function

## Synopsis

```
#include <Xm/PushB.h>
 Widget XmCreatePushButton (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreatePushButton** creates an instance of a PushButton widget and returns the associated widget ID.

*parent*

Specifies the parent widget ID

*name*

Specifies the name of the created widget

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of PushButton and its associated resources, see **[xmpushbutton](https://linux.die.net/man/3/xmpushbutton)** (3).

## Return

Returns the PushButton widget ID.

## Related

**[xmpushbutton](https://linux.die.net/man/3/xmpushbutton)** (3).

## Referenced By

**[xmvacreatemanagedpushbutton](https://linux.die.net/man/3/xmvacreatemanagedpushbutton)** (3)