---
title: xmcvtbytestreamtoxmstring(3) - Linux man page
source: "https://linux.die.net/man/3/xmcvtbytestreamtoxmstring"
---

# xmcvtbytestreamtoxmstring(3) - Linux man page

## Name

**XmCvtByteStreamToXmString** - A compound string function that converts from a compound string in Byte Stream format to a compound string

## Synopsis

```
#include <Xm/Xm.h>
 XmString XmCvtByteStreamToXmString (
 unsigned char *property );
```

## Description

**XmCvtByteStreamToXmString** converts a stream of bytes representing a compound string in Byte Stream format to a compound string. This routine is typically used by the destination of a data transfer operation to produce a compound string from a transferred Byte Stream representation.

*property*

Specifies a compound string representation in Byte Stream format.

## Return

Returns a compound string. The function allocates space to hold the returned compound string. The application is responsible for managing this allocated space. The application can recover this allocated space by calling **XmStringFree** .

## Related

**[xmstring](https://linux.die.net/man/3/xmstring)** (3), **[xmcvtxmstringtobytestream](https://linux.die.net/man/3/xmcvtxmstringtobytestream)** (3), and **[xmstringfree](https://linux.die.net/man/3/xmstringfree)** (3).