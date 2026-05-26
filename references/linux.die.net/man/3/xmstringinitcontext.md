---
title: xmstringinitcontext(3) - Linux man page
source: "https://linux.die.net/man/3/xmstringinitcontext"
---

# xmstringinitcontext(3) - Linux man page

## Name

**XmStringInitContext** - A compound string function that creates a data structure for scanning an XmString component by component

## Synopsis

```
#include <Xm/Xm.h>
 Boolean XmStringInitContext (
 XmStringContext * context ,
 XmString string );
```

## Description

**XmStringInitContext** creates a context to allow applications to read out the contents of a compound string component by component. A Boolean status is returned to indicate that the context could not be initalized.

If the function returns True, the function will allocate space to hold the returned *context* . The application is responsible for managing the allocated space. The memory can be recovered by calling **XmStringFreeContext** .

*context*

Specifies a pointer to the allocated context

*string*

Specifies the string

## Return

Returns True if the context was allocated

## Related

**[xmstringcreate](https://linux.die.net/man/3/xmstringcreate)** (3).

## Referenced By

**[xmstring](https://linux.die.net/man/3/xmstring)** (3), **[xmstringfreecontext](https://linux.die.net/man/3/xmstringfreecontext)** (3), **[xmstringgetnextcomponent](https://linux.die.net/man/3/xmstringgetnextcomponent)** (3), **[xmstringgetnextsegment](https://linux.die.net/man/3/xmstringgetnextsegment)** (3), **[xmstringpeeknextcomponent](https://linux.die.net/man/3/xmstringpeeknextcomponent)** (3)