---
title: xmcreatemainwindow(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreatemainwindow"
---

# xmcreatemainwindow(3) - Linux man page

## Name

**XmCreateMainWindow** - The MainWindow widget creation function

## Synopsis

```
#include <Xm/MainW.h>
 Widget XmCreateMainWindow (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreateMainWindow** creates an instance of a MainWindow widget and returns the associated widget ID.

*parent*

Specifies the parent widget ID

*name*

Specifies the name of the created widget

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of MainWindow and its associated resources, see **[xmmainwindow](https://linux.die.net/man/3/xmmainwindow)** (3).

## Return

Returns the MainWindow widget ID.

## Related

**[xmmainwindow](https://linux.die.net/man/3/xmmainwindow)** (3).

## Referenced By

**[xmvacreatemanagedmainwindow](https://linux.die.net/man/3/xmvacreatemanagedmainwindow)** (3)