---
title: xmstringpeeknextcomponent(3) - Linux man page
source: "https://linux.die.net/man/3/xmstringpeeknextcomponent"
---

# xmstringpeeknextcomponent(3) - Linux man page

## Name

**XmStringPeekNextComponent** - A compound string function that returns the component type of the next component to be fetched

## Synopsis

```
#include <Xm/Xm.h>
 XmStringComponentType XmStringPeekNextComponent (
 XmStringContext context );
```

## Description

This function is obsolete and exists for compatibility with previous releases. It is replaced by **XmStringPeekNextTriple** . **XmStringPeekNextComponent** examines the next component that would be fetched by **XmStringGetNextComponent** and returns the component type.

*context*

Specifies the string context structure that was allocated by the **XmStringInitContext** function

## Return

Returns the type of component found. Refer to the **[xmstringcomponenttype](https://linux.die.net/man/3/xmstringcomponenttype)** (3) reference page for a list of component types.

## Related

**[xmstringcomponenttype](https://linux.die.net/man/3/xmstringcomponenttype)** (3), **[xmstringcreate](https://linux.die.net/man/3/xmstringcreate)** (3), **[xmstringgetnextcomponent](https://linux.die.net/man/3/xmstringgetnextcomponent)** (3), and **[xmstringinitcontext](https://linux.die.net/man/3/xmstringinitcontext)** (3).

## Referenced By

**[xmstring](https://linux.die.net/man/3/xmstring)** (3)