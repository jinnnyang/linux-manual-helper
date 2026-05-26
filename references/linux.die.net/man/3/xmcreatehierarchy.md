---
title: xmcreatehierarchy(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreatehierarchy"
---

# xmcreatehierarchy(3) - Linux man page

## Name

**XmCreateHierarchy** - The Hierarchy widget creation function

## Synopsis

```
#include <Xm/Hierarchy.h>
 Widget XmCreateHierarchy (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreateHierarchy** creates an instance of a Hierarchy widget and returns the associated widget ID.

*parent*

Specifies the parent widget ID

*name*

Specifies the name of the created widget

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of Hierarchy and its associated resources, see **[xmhierarchy](https://linux.die.net/man/3/xmhierarchy)** (3).

## Return

Returns the Hierarchy widget ID.

## Related

**[xmhierarchy](https://linux.die.net/man/3/xmhierarchy)** (3).

## Referenced By

**[xmoutline](https://linux.die.net/man/3/xmoutline)** (3), **[xmvacreatemanagedhierarchy](https://linux.die.net/man/3/xmvacreatemanagedhierarchy)** (3)