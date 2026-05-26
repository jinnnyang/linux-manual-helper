---
title: xmrendertablefree(3) - Linux man page
source: "https://linux.die.net/man/3/xmrendertablefree"
---

# xmrendertablefree(3) - Linux man page

## Name

**XmRenderTableFree** - A render table function that recovers memory

## Synopsis

```
#include <Xm/Xm.h>
 void XmRenderTableFree (
 XmRenderTable table );
```

## Description

**XmRenderTableFree** frees the memory associated with the specified render *table* .

*table*

Specifies the table to be freed.

## Related

**[xmrendition](https://linux.die.net/man/3/xmrendition)** (3).

## Referenced By

**[xmrendertable](https://linux.die.net/man/3/xmrendertable)** (3), **[xmrendertableaddrenditions](https://linux.die.net/man/3/xmrendertableaddrenditions)** (3), **[xmrendertablecopy](https://linux.die.net/man/3/xmrendertablecopy)** (3), **[xmrendertablecvtfromprop](https://linux.die.net/man/3/xmrendertablecvtfromprop)** (3), **[xmrendertableremoverenditions](https://linux.die.net/man/3/xmrendertableremoverenditions)** (3)