---
title: xmcreatedragicon(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreatedragicon"
---

# xmcreatedragicon(3) - Linux man page

## Name

**XmCreateDragIcon** - A Drag and Drop function that creates a DragIcon widget

## Synopsis

```
#include <Xm/DragIcon.h>
 Widget XmCreateDragIcon (
 Widget widget ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreateDragIcon** creates a DragIcon and returns the associated widget ID.

*widget*

Specifies the ID of the widget that the function uses to access default values for visual attributes of the DragIcon. This widget may be different than the actual parent of the DragIcon.

*name*

Specifies the name of the DragIcon widget.

*arglist*

Specifies the argument list.

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* ).
For a complete definition of DragIcon and its associated resources, see **[xmdragicon](https://linux.die.net/man/3/xmdragicon)** (3).

## Return

The function creates a DragIcon and returns the associated widget ID.

## Related

**[xmdragcontext](https://linux.die.net/man/3/xmdragcontext)** (3), **[xmdragicon](https://linux.die.net/man/3/xmdragicon)** (3), and **[xmscreen](https://linux.die.net/man/3/xmscreen)** (3).