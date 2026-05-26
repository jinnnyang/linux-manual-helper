---
title: xmcreatetextfield(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreatetextfield"
---

# xmcreatetextfield(3) - Linux man page

## Name

**XmCreateTextField** - The TextField widget creation function

## Synopsis

```
#include <Xm/TextF.h>
 Widget XmCreateTextField (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreateTextField** creates an instance of a TextField widget and returns the associated widget ID.

*parent*

Specifies the parent widget ID

*name*

Specifies the name of the created widget

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of TextField and its associated resources, see **[xmtextfield](https://linux.die.net/man/3/xmtextfield)** (3).

## Return

Returns the TextField widget ID.

## Related

**[xmtextfield](https://linux.die.net/man/3/xmtextfield)** (3).

## Referenced By

**[xmvacreatemanagedtextfield](https://linux.die.net/man/3/xmvacreatemanagedtextfield)** (3)