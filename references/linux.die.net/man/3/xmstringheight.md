---
title: xmstringheight(3) - Linux man page
source: "https://linux.die.net/man/3/xmstringheight"
---

# xmstringheight(3) - Linux man page

## Name

**XmStringHeight** - A compound string function that returns the line height of the given compound string

## Synopsis

```
#include <Xm/Xm.h>
 Dimension XmStringHeight (
 XmRenderTable rendertable ,
 XmString string );
```

## Description

**XmStringHeight** returns the height, in pixels, of the sum of all the line heights of the given compound string. Separator components delimit lines.

*rendertable*
: Specifies the render table

*string*

Specifies the string

## Return

Returns the height of the specified string.

## Related

**[xmstringcreate](https://linux.die.net/man/3/xmstringcreate)** (3).

## Referenced By

**[xmstring](https://linux.die.net/man/3/xmstring)** (3)