---
title: xmcreatearrowbutton(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreatearrowbutton"
---

# xmcreatearrowbutton(3) - Linux man page

## Name

**XmCreateArrowButton** - The ArrowButton widget creation function

## Synopsis

```
#include <Xm/ArrowB.h>
 Widget XmCreateArrowButton (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreateArrowButton** creates an instance of an ArrowButton widget and returns the associated widget ID.

*parent*

Specifies the parent widget ID

*name*

Specifies the name of the created widget

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of ArrowButton and its associated resources, see **[xmarrowbutton](https://linux.die.net/man/3/xmarrowbutton)** (3).

## Return

Returns the ArrowButton widget ID.

## Related

**[xmarrowbutton](https://linux.die.net/man/3/xmarrowbutton)** (3).

## Referenced By

**[xmvacreatemanagedarrowbutton](https://linux.die.net/man/3/xmvacreatemanagedarrowbutton)** (3)