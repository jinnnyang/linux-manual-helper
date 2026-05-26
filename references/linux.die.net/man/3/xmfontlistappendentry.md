---
title: xmfontlistappendentry(3) - Linux man page
source: "https://linux.die.net/man/3/xmfontlistappendentry"
---

# xmfontlistappendentry(3) - Linux man page

## Name

**XmFontListAppendEntry** - A font list function that appends an entry to a font list

## Synopsis

```
#include <Xm/Xm.h>
 XmFontList XmFontListAppendEntry (
 XmFontList oldlist ,
 XmFontListEntry entry );
```

## Description

**XmFontListAppendEntry** creates a new font list that contains the contents of *oldlist* . This function copies the contents of the font list entry being added into this new font list. If *oldlist* is NULL, **XmFontListAppendEntry** creates a new font list containing only the single entry specified.

This function deallocates the original font list after extracting the required information. The caller must free the font list entry by using **XmFontListEntryFree** .

*oldlist*

Specifies the font list to be added to

*entry*

Specifies the font list entry to be added

## Return

If *entry* is NULL, returns *oldlist* ; otherwise, returns a new font list.

## Related

**[xmfontlist](https://linux.die.net/man/3/xmfontlist)** (3), **[xmfontlistentrycreate](https://linux.die.net/man/3/xmfontlistentrycreate)** (3), **[xmfontlistentryfree](https://linux.die.net/man/3/xmfontlistentryfree)** (3), **[xmfontlistentryload](https://linux.die.net/man/3/xmfontlistentryload)** (3), **[xmfontlistfree](https://linux.die.net/man/3/xmfontlistfree)** (3), and **[xmfontlistremoveentry](https://linux.die.net/man/3/xmfontlistremoveentry)** (3).

## Referenced By

**[xmfontlistadd](https://linux.die.net/man/3/xmfontlistadd)** (3), **[xmfontlistcreate](https://linux.die.net/man/3/xmfontlistcreate)** (3), **[xmlabel](https://linux.die.net/man/3/xmlabel)** (3), **[xmlist](https://linux.die.net/man/3/xmlist)** (3), **[xmstringcreate](https://linux.die.net/man/3/xmstringcreate)** (3), **[xmtext](https://linux.die.net/man/3/xmtext)** (3), **[xmtextfield](https://linux.die.net/man/3/xmtextfield)** (3)