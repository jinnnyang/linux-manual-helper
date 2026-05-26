---
title: xmcreatemultilist(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreatemultilist"
---

# xmcreatemultilist(3) - Linux man page

## Name

**XmCreateMultiList** - The MultiList widget creation function

## Synopsis

```
#include <Xm/MultiList.h>
 Widget XmCreateMultiList (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreateMultiList** creates an instance of a MultiList widget and returns the associated widget ID.

*parent*

Specifies the parent widget ID

*name*

Specifies the name of the created widget

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of MultiList and its associated resources, see **[xmmultilist](https://linux.die.net/man/3/xmmultilist)** (3).

## Return

Returns the MultiList widget ID.

## Related

**[xmmultilist](https://linux.die.net/man/3/xmmultilist)** (3).

## Referenced By

**[xmvacreatemultilist](https://linux.die.net/man/3/xmvacreatemultilist)** (3)