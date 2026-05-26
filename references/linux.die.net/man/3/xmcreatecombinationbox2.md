---
title: xmcreatecombinationbox2(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreatecombinationbox2"
---

# xmcreatecombinationbox2(3) - Linux man page

## Name

**XmCreateCombinationBox2** - The CombinationBox2 widget creation function

## Synopsis

```
#include <Xm/ArrowB.h>
 Widget XmCreateCombinationBox2 (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreateCombinationBox2** creates an instance of an ArrowButton widget and returns the associated widget ID.

*parent*

Specifies the parent widget ID

*name*

Specifies the name of the created widget

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of ArrowButton and its associated resources, see **XmCombinationBox2** (3).

## Return

Returns the CombinationBox2 widget ID.

## Related

**XmCombinationBox2** (3).

## Referenced By

**[xmvacreatemanagedcombinationbox2](https://linux.die.net/man/3/xmvacreatemanagedcombinationbox2)** (3)