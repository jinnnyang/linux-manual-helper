---
title: xmmapsegmentencoding(3) - Linux man page
source: "https://linux.die.net/man/3/xmmapsegmentencoding"
---

# xmmapsegmentencoding(3) - Linux man page

## Name

**XmMapSegmentEncoding** - A compound string function that returns the compound text encoding format associated with the specified font list tag

## Synopsis

```
#include <Xm/Xm.h>
 char * XmMapSegmentEncoding (
 char *fontlist_tag );
```

## Description

**XmMapSegmentEncoding** searches the segment encoding registry for an entry that matches the specified font list tag and returns a copy of the associated compound text encoding format. The application is responsible for freeing the storage associated with the returned data by calling **XtFree** .

*fontlist_tag*
: Specifies the compound string font list tag

## Return

Returns a copy of the associated compound text encoding format if the font list tag is found in the registry; otherwise, returns NULL.

## Related

**[xmcvtxmstringtoct](https://linux.die.net/man/3/xmcvtxmstringtoct)** (3), **[xmfontlist](https://linux.die.net/man/3/xmfontlist)** (3), **[xmregistersegmentencoding](https://linux.die.net/man/3/xmregistersegmentencoding)** (3), and **[xmstring](https://linux.die.net/man/3/xmstring)** (3).