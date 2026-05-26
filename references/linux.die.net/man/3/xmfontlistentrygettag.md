---
title: xmfontlistentrygettag(3) - Linux man page
source: "https://linux.die.net/man/3/xmfontlistentrygettag"
---

# xmfontlistentrygettag(3) - Linux man page

## Name

**XmFontListEntryGetTag** - A font list function that retrieves the tag of a font list entry

## Synopsis

```
#include <Xm/Xm.h>
 char* XmFontListEntryGetTag (
 XmFontListEntry entry );
```

## Description

**XmFontListEntryGetTag** retrieves a copy of the tag of the specified font list entry. This routine allocates memory for the tag string that must be freed by the application.

*entry*

Specifies the font list entry

## Return

Returns the tag for the font list entry. The function allocates space to hold the returned tag. The application is responsible for managing the allocated space. The application can recover the allocated space by calling **XtFree** .

## Related

**[xmfontlist](https://linux.die.net/man/3/xmfontlist)** (3), **[xmfontlistentrycreate](https://linux.die.net/man/3/xmfontlistentrycreate)** (3), **[xmfontlistentrygetfont](https://linux.die.net/man/3/xmfontlistentrygetfont)** (3), **[xmfontlistentryload](https://linux.die.net/man/3/xmfontlistentryload)** (3), and **[xmfontlistnextentry](https://linux.die.net/man/3/xmfontlistnextentry)** (3).

## Referenced By

**[xmstringcreate](https://linux.die.net/man/3/xmstringcreate)** (3)