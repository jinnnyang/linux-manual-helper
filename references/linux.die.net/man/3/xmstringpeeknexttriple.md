---
title: xmstringpeeknexttriple(3) - Linux man page
source: "https://linux.die.net/man/3/xmstringpeeknexttriple"
---

# xmstringpeeknexttriple(3) - Linux man page

## Name

**XmStringPeekNextTriple** - A function that returns the component type of the next component

## Synopsis

```
#include <Xm/Xm.h>
 XmStringComponentType XmStringPeekNextTriple (
 XmStringContext context );
```

## Description

**XmStringPeekNextTriple** examines the next component that would be fetched by **XmStringGetNextTriple** and returns the component type.

*context*

Specifies the string context structure that was allocated by the **XmStringInitContext** function.

## Return

Returns the type of the component found. Refer to the **[xmstringcomponenttype](https://linux.die.net/man/3/xmstringcomponenttype)** (3) reference page for a list of component types.

## Related

**[xmstring](https://linux.die.net/man/3/xmstring)** (3), **[xmstringcomponenttype](https://linux.die.net/man/3/xmstringcomponenttype)** (3), and **[xmstringgetnexttriple](https://linux.die.net/man/3/xmstringgetnexttriple)** (3).