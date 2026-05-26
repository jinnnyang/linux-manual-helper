---
title: "xmcreatelist(3): List widget creation function - Linux man page"
source: "https://linux.die.net/man/3/xmcreatelist"
---

# xmcreatelist(3) - Linux man page

## Name

**XmCreateList** - The List widget creation function

## Synopsis

```
#include <Xm/List.h>
 Widget XmCreateList (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreateList** creates an instance of a List widget and returns the associated widget ID.

*parent*

Specifies the parent widget ID

*name*

Specifies the name of the created widget

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of List and its associated resources, see **[xmlist](https://linux.die.net/man/3/xmlist)** (3).

## Return

Returns the List widget ID.

## Related

**[xmlist](https://linux.die.net/man/3/xmlist)** (3).

## Referenced By

**[xmvacreatemanagedlist](https://linux.die.net/man/3/xmvacreatemanagedlist)** (3)