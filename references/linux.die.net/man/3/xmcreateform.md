---
title: "xmcreateform(3): Form widget creation function - Linux man page"
source: "https://linux.die.net/man/3/xmcreateform"
---

# xmcreateform(3) - Linux man page

## Name

**XmCreateForm** - The Form widget creation function

## Synopsis

```
#include <Xm/Form.h>
 Widget XmCreateForm (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreateForm** creates an instance of a Form widget and returns the associated widget ID.

*parent*

Specifies the parent widget ID

*name*

Specifies the name of the created widget

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of Form and its associated resources, see **[xmform](https://linux.die.net/man/3/xmform)** (3).

## Return

Returns the Form widget ID.

## Related

**[xmform](https://linux.die.net/man/3/xmform)** (3).

## Referenced By

**[xmvacreatemanagedform](https://linux.die.net/man/3/xmvacreatemanagedform)** (3)