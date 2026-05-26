---
title: xmrendertablecopy(3) - Linux man page
source: "https://linux.die.net/man/3/xmrendertablecopy"
---

# xmrendertablecopy(3) - Linux man page

## Name

**XmRenderTableCopy** - A render table function that copies renditions

## Synopsis

```
#include <Xm/Xm.h>
 XmRenderTable XmRenderTableCopy (
 XmRenderTable table ,
 XmStringTag *tags ,
 int tag_count );
```

## Description

**XmRenderTableCopy** creates a new render table which will contain the renditions of the *table* whose tags match those in *tags* .

*table*

Specifies the table containing the renditions to be copied.

*tags*

Specifies an array of tags, whose corresponding renditions are to be copied. NULL indicates that the complete table should be copied.

*tag_count*

Specifies the number of tags in *tags* .

## Return

Returns NULL if *table* is NULL. Otherwise, this function returns the new render table. This function allocates space to hold the new render table. The application is responsible for managing this allocated space. The application can recover this allocated space by calling **XmRenderTableFree** .

## Related

**[xmrendition](https://linux.die.net/man/3/xmrendition)** (3) and **[xmrendertablefree](https://linux.die.net/man/3/xmrendertablefree)** (3).

## Referenced By

**[xmrendertable](https://linux.die.net/man/3/xmrendertable)** (3)