---
title: xmrenditionfree(3) - Linux man page
source: "https://linux.die.net/man/3/xmrenditionfree"
---

# xmrenditionfree(3) - Linux man page

## Name

**XmRenditionFree** - A convenience function that frees a rendition

## Synopsis

```
#include <Xm/Xm.h>
 void XmRenditionFree (
 XmRendition rendition );
```

## Description

**XmRenditionFree** recovers memory used by *rendition* .

*rendition*

Specifies the rendition to be freed.

## Related

**[xmrendition](https://linux.die.net/man/3/xmrendition)** (3).

## Referenced By

**[xmrenditioncreate](https://linux.die.net/man/3/xmrenditioncreate)** (3)