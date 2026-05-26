---
title: xmstringwidth(3) - Linux man page
source: "https://linux.die.net/man/3/xmstringwidth"
---

# xmstringwidth(3) - Linux man page

## Name

**XmStringWidth** - A compound string function that returns the width of the widest line in a compound string

## Synopsis

```
#include <Xm/Xm.h>
 Dimension XmStringWidth (
 XmRenderTable rendertable ,
 XmString string );
```

## Description

**XmStringWidth** returns the width, in pixels, of the widest line in the provided compound string.

*rendertable*
: Specifies the render table

*string*

Specifies the string

## Return

Returns the width of the compound string.

## Related

**[xmstringcreate](https://linux.die.net/man/3/xmstringcreate)** (3).

## Referenced By

**[xmstring](https://linux.die.net/man/3/xmstring)** (3)