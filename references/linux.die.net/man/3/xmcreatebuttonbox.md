---
title: xmcreatebuttonbox(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreatebuttonbox"
---

# xmcreatebuttonbox(3) - Linux man page

## Name

**XmCreateButtonBox** - The ButtonBox widget creation function

## Synopsis

```
#include <Xm/ButtonBox.h>
 Widget XmCreateButtonBox (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreateButtonBox** creates an instance of a ButtonBox widget and returns the associated widget ID.

*parent*

Specifies the parent widget ID

*name*

Specifies the name of the created widget

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of ButtonBox and its associated resources, see **[xmbuttonbox](https://linux.die.net/man/3/xmbuttonbox)** (3).

## Return

Returns the BulletinBoard widget ID.

## Related

**XmButonBox** (3).

## Referenced By

**[xmvacreatemanagedbuttonbox](https://linux.die.net/man/3/xmvacreatemanagedbuttonbox)** (3)