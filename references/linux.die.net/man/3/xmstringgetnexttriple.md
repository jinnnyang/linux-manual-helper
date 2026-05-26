---
title: xmstringgetnexttriple(3) - Linux man page
source: "https://linux.die.net/man/3/xmstringgetnexttriple"
---

# xmstringgetnexttriple(3) - Linux man page

## Name

**XmStringGetNextTriple** - An XmString function that returns the type, length, and value of the next component in the compound string

## Synopsis

```
#include <Xm/Xm.h>
 XmStringComponentType XmStringGetNextTriple (
 XmStringContext context ,
 unsigned int *length ,
 XtPointer *value );
```

## Description

**XmStringGetNextTriple** returns the type, length, and value of the next component in the compound string identified by *context* . This function returns one component at a time.

*context*

Specifies the string context structure that was allocated by the **XmStringInitContext** function.

*length*

Specifies a pointer to the length of the value of the returned component.

*value*

Specifies a pointer to the value of the returned component. If the returned value is not NULL, the function allocates space to hold the returned value. When the application no longer needs the returned compound string, the application should call **XtFree** .

## Return

Returns the type of the component found. Refer to the **[xmstringcomponenttype](https://linux.die.net/man/3/xmstringcomponenttype)** (3) reference page for a list of component types.

## Related

**[xmdirection](https://linux.die.net/man/3/xmdirection)** (3), **[xmstring](https://linux.die.net/man/3/xmstring)** (3), **[xmstringcomponenttype](https://linux.die.net/man/3/xmstringcomponenttype)** (3), **[xmstringgetnextcomponent](https://linux.die.net/man/3/xmstringgetnextcomponent)** (3), and **[xmstringpeeknexttriple](https://linux.die.net/man/3/xmstringpeeknexttriple)** (3).