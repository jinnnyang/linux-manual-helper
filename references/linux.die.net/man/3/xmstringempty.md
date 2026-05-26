---
title: xmstringempty(3) - Linux man page
source: "https://linux.die.net/man/3/xmstringempty"
---

# xmstringempty(3) - Linux man page

## Name

**XmStringEmpty** - A compound string function that provides information on the existence of non-zero-length text components

## Synopsis

```
#include <Xm/Xm.h>
 Boolean XmStringEmpty (
 XmString s1 );
```

## Description

**XmStringEmpty** returns a Boolean value indicating whether any non-zero-length text components exist in the provided compound string. It returns True if there are no text segments in the string. If this routine is passed NULL as the string, it returns True.

*s1*

Specifies the compound string

## Return

Returns True if there are no text segments in the string. If this routine is passed NULL as the string, it returns True.

## Related

**[xmstringcreate](https://linux.die.net/man/3/xmstringcreate)** (3).

## Referenced By

**[xmstring](https://linux.die.net/man/3/xmstring)** (3)