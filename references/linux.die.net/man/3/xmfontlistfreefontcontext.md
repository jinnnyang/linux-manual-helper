---
title: xmfontlistfreefontcontext(3) - Linux man page
source: "https://linux.die.net/man/3/xmfontlistfreefontcontext"
---

# xmfontlistfreefontcontext(3) - Linux man page

## Name

**XmFontListFreeFontContext** - A font list function that instructs the toolkit that the font list context is no longer needed

## Synopsis

```
#include <Xm/Xm.h>
 void XmFontListFreeFontContext (
 XmFontContext context );
```

## Description

**XmFontListFreeFontContext** instructs the toolkit that the context is no longer needed and will not be used without reinitialization.

*context*

Specifies the font list context structure that was allocated by the **XmFontListInitFontContext** function

## Related

**[xmfontlistinitfontcontext](https://linux.die.net/man/3/xmfontlistinitfontcontext)** (3) and **[xmfontlistnextentry](https://linux.die.net/man/3/xmfontlistnextentry)** (3).

## Referenced By

**[xmfontlist](https://linux.die.net/man/3/xmfontlist)** (3), **[xmstringcreate](https://linux.die.net/man/3/xmstringcreate)** (3)