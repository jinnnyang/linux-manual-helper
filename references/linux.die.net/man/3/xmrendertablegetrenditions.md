---
title: xmrendertablegetrenditions(3) - Linux man page
source: "https://linux.die.net/man/3/xmrendertablegetrenditions"
---

# xmrendertablegetrenditions(3) - Linux man page

## Name

**XmRenderTableGetRenditions** - A convenience function that matches rendition tags

## Synopsis

```
#include <Xm/Xm.h>
 XmRendition *XmRenderTableGetRenditions (
 XmRenderTable table ,
 XmStringTag *tags ,
 Cardinal tag_count );
```

## Description

**XmRenderTableGetRenditions** searches *table* and returns an array of copies of the renditions whose **XmNtag** resources match a tag in *tags* . If no renditions match, then NULL is returned. The size of the returned array is *tag_count* . The **XmNtag** resource of each rendition will match the corresponding tag in *tags* . If no match is found for a particular tag, the corresponding slot in the return value will be NULL.

It is the responsibility of the caller to call the **XmRenditionFree** function to free the new renditions, and the **XtFree** function to free the array.

*table*

Specifies the table containing renditions to be searched.

*tags*

Specifies the tags to search for.

*tag_count*

Specifies the number of tags in *tags* .

## Return

Returns NULL if there is no match; otherwise, this function returns an array of new **XmRendition** s.

## Related

**[xmrendertablegetrendition](https://linux.die.net/man/3/xmrendertablegetrendition)** (3), **[xmrendertablegettags](https://linux.die.net/man/3/xmrendertablegettags)** (3), and **[xmrendition](https://linux.die.net/man/3/xmrendition)** (3).

## Referenced By

**[xmrendertable](https://linux.die.net/man/3/xmrendertable)** (3)