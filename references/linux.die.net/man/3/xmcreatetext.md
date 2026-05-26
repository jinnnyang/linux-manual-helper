---
title: "xmcreatetext(3): Text widget creation function - Linux man page"
source: "https://linux.die.net/man/3/xmcreatetext"
---

# xmcreatetext(3) - Linux man page

## Name

**XmCreateText** - The Text widget creation function

## Synopsis

```
#include <Xm/Text.h>
 Widget XmCreateText (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreateText** creates an instance of a Text widget and returns the associated widget ID.

*parent*

Specifies the parent widget ID

*name*

Specifies the name of the created widget

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of Text and its associated resources, see **[xmtext](https://linux.die.net/man/3/xmtext)** (3).

## Return

Returns the Text widget ID.

## Related

**[xmtext](https://linux.die.net/man/3/xmtext)** (3).

## Referenced By

**[xmvacreatemanagedtext](https://linux.die.net/man/3/xmvacreatemanagedtext)** (3)