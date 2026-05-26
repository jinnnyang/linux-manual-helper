---
title: xmcreatedialogshell(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreatedialogshell"
---

# xmcreatedialogshell(3) - Linux man page

## Name

**XmCreateDialogShell** - The DialogShell widget creation function

## Synopsis

```
#include <Xm/DialogS.h>
 Widget XmCreateDialogShell (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreateDialogShell** creates an instance of a DialogShell widget and returns the associated widget ID.

*parent*

Specifies the parent widget ID

*name*

Specifies the name of the created widget

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of DialogShell and its associated resources, see **[xmdialogshell](https://linux.die.net/man/3/xmdialogshell)** (3).

## Return

Returns the DialogShell widget ID.

## Related

**[xmdialogshell](https://linux.die.net/man/3/xmdialogshell)** (3).