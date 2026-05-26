---
title: xmfontlistnextentry(3) - Linux man page
source: "https://linux.die.net/man/3/xmfontlistnextentry"
---

# xmfontlistnextentry(3) - Linux man page

## Name

**XmFontListNextEntry** - A font list function that returns the next entry in a font list

## Synopsis

```
#include <Xm/Xm.h>
 XmFontListEntry XmFontListNextEntry (
 XmFontContext context );
```

## Description

**XmFontListNextEntry** returns the next entry in the font list. The application uses the **XmFontListInitFontContext** routine to create a font list context. The first call to **XmFontListNextEntry** sets the context to the first entry in the font list. The application then calls **XmFontListNextEntry** repeatedly with the same context. Each succeeding call accesses the next entry of the font list. When finished, the application calls **XmFontListFreeFontContext** to free the allocated font list context.

*context*

Specifies the font list context

## Return

Returns NULL if the context does not refer to a valid entry or if it is at the end of the font list; otherwise, it returns a font list entry. If the function does return a font list entry, the font list entry is not a copy. Therefore, the application should not free the returned font list entry.

## Related

**[xmfontlist](https://linux.die.net/man/3/xmfontlist)** (3), **[xmfontlistentryfree](https://linux.die.net/man/3/xmfontlistentryfree)** (3), **[xmfontlistentrygetfont](https://linux.die.net/man/3/xmfontlistentrygetfont)** (3), **[xmfontlistentrygettag](https://linux.die.net/man/3/xmfontlistentrygettag)** (3), **[xmfontlistfreefontcontext](https://linux.die.net/man/3/xmfontlistfreefontcontext)** (3), and **[xmfontlistinitfontcontext](https://linux.die.net/man/3/xmfontlistinitfontcontext)** (3).

## Referenced By

**[xmfontlistgetnextfont](https://linux.die.net/man/3/xmfontlistgetnextfont)** (3), **[xmstringcreate](https://linux.die.net/man/3/xmstringcreate)** (3)