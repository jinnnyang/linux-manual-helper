---
title: xmfontlistentrygetfont(3) - Linux man page
source: "https://linux.die.net/man/3/xmfontlistentrygetfont"
---

# xmfontlistentrygetfont(3) - Linux man page

## Name

**XmFontListEntryGetFont** - A font list function that retrieves font information from a font list entry

## Synopsis

```
#include <Xm/Xm.h>
 XtPointer XmFontListEntryGetFont (
 XmFontListEntry entry ,
 XmFontType *type_return );
```

## Description

**XmFontListEntryGetFont** retrieves font information for a specified font list entry. If the font list entry contains a font, *type_return* returns **XmFONT_IS_FONT** and the function returns a pointer to an **XFontStruct** . If the font list entry contains a font set, *type_return* returns **XmFONT_IS_FONTSET** and the function returns the **XFontSet** .

*entry*

Specifies the font list entry.
*type_return*
: Specifies a pointer to the type of the font element for the current entry. Valid values are **XmFONT_IS_FONT** and **XmFONT_IS_FONTSET** .

The returned **XFontSet** or **XFontStruct** is not a copy of the toolkit data and must not be freed.

## Return

Returns an **XFontSet** or a pointer to an **XFontStruct** structure.

## Related

**[xmfontlist](https://linux.die.net/man/3/xmfontlist)** (3), **[xmfontlistentrycreate](https://linux.die.net/man/3/xmfontlistentrycreate)** (3), **[xmfontlistentrygettag](https://linux.die.net/man/3/xmfontlistentrygettag)** (3) **[xmfontlistentryload](https://linux.die.net/man/3/xmfontlistentryload)** (3), and **[xmfontlistnextentry](https://linux.die.net/man/3/xmfontlistnextentry)** (3).

## Referenced By

**[xmstringcreate](https://linux.die.net/man/3/xmstringcreate)** (3)