---
title: xmcreatescale(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreatescale"
---

# xmcreatescale(3) - Linux man page

## Name

**XmCreateScale** - The Scale widget creation function

## Synopsis

```
#include <Xm/Scale.h>
 Widget XmCreateScale (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreateScale** creates an instance of a Scale widget and returns the associated widget ID.

*parent*

Specifies the parent widget ID

*name*

Specifies the name of the created widget

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of Scale and its associated resources, see **[xmscale](https://linux.die.net/man/3/xmscale)** (3).

## Return

Returns the Scale widget ID.

## Related

**[xmscale](https://linux.die.net/man/3/xmscale)** (3).

## Referenced By

**[xmvacreatemanagedscale](https://linux.die.net/man/3/xmvacreatemanagedscale)** (3)