---
title: xmfontlistentrycreate(3) - Linux man page
source: "https://linux.die.net/man/3/xmfontlistentrycreate"
---

# xmfontlistentrycreate(3) - Linux man page

## Name

**XmFontListEntryCreate** - A font list function that creates a font list entry

## Synopsis

```
#include <Xm/Xm.h>
 XmFontListEntry XmFontListEntryCreate (
 char *tag ,
 XmFontType type ,
 XtPointer font );
```

## Description

**XmFontListEntryCreate** creates a font list entry that contains either a font or font set and is identified by a tag.

*tag*

Specifies a NULL terminated string for the tag of the font list entry. The tag may be specified as **XmFONTLIST_DEFAULT_TAG** , which is used to identify the default font list element in a font list.

*type*

Specifies whether the *font* argument is a font structure or a font set. Valid values are **XmFONT_IS_FONT** and **XmFONT_IS_FONTSET** .

*font*

Specifies either an **XFontSet** returned by **XCreateFontSet** or a pointer to an **XFontStruct** returned by **XLoadQueryFont** .
The toolkit does not copy the X Font structure specified by the *font* argument. Therefore, an application programmer must not free **XFontStruct** or **XFontSet** until all font lists and/or font entries that reference it have been freed.

## Return

Returns a font list entry. The function allocates space to hold the returned font list entry. The application is responsible for managing the allocated space. The application can recover the allocated space by calling **XmFontListEntryFree** .

## Related

**[xmfontlist](https://linux.die.net/man/3/xmfontlist)** (3), **[xmfontlistappendentry](https://linux.die.net/man/3/xmfontlistappendentry)** (3), **[xmfontlistentryfree](https://linux.die.net/man/3/xmfontlistentryfree)** (3), **[xmfontlistentrygetfont](https://linux.die.net/man/3/xmfontlistentrygetfont)** (3), **[xmfontlistentrygettag](https://linux.die.net/man/3/xmfontlistentrygettag)** (3), **[xmfontlistentryload](https://linux.die.net/man/3/xmfontlistentryload)** (3), and **[xmfontlistremoveentry](https://linux.die.net/man/3/xmfontlistremoveentry)** (3).

## Referenced By

**[xmstringcreate](https://linux.die.net/man/3/xmstringcreate)** (3)