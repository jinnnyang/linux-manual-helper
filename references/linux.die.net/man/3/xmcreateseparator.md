---
title: xmcreateseparator(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreateseparator"
---

# xmcreateseparator(3) - Linux man page

## Name

**XmCreateSeparator** - The Separator widget creation function

## Synopsis

```
#include <Xm/Separator.h>
 Widget XmCreateSeparator (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreateSeparator** creates an instance of a Separator widget and returns the associated widget ID.

*parent*

Specifies the parent widget ID

*name*

Specifies the name of the created widget

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of Separator and its associated resources, see **[xmseparator](https://linux.die.net/man/3/xmseparator)** (3).

## Return

Returns the Separator widget ID.

## Related

**[xmseparator](https://linux.die.net/man/3/xmseparator)** (3).