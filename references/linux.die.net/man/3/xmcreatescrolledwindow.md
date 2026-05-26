---
title: xmcreatescrolledwindow(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreatescrolledwindow"
---

# xmcreatescrolledwindow(3) - Linux man page

## Name

**XmCreateScrolledWindow** - The ScrolledWindow widget creation function

## Synopsis

```
#include <Xm/ScrolledW.h>
 Widget XmCreateScrolledWindow (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreateScrolledWindow** creates an instance of a ScrolledWindow widget and returns the associated widget ID.

*parent*

Specifies the parent widget ID

*name*

Specifies the name of the created widget

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of ScrolledWindow and its associated resources, see **[xmscrolledwindow](https://linux.die.net/man/3/xmscrolledwindow)** (3).

## Return

Returns the ScrolledWindow widget ID.

## Related

**[xmscrolledwindow](https://linux.die.net/man/3/xmscrolledwindow)** (3).

## Referenced By

**[xmvacreatemanagedscrolledwindow](https://linux.die.net/man/3/xmvacreatemanagedscrolledwindow)** (3)