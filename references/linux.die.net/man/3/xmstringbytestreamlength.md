---
title: xmstringbytestreamlength(3) - Linux man page
source: "https://linux.die.net/man/3/xmstringbytestreamlength"
---

# xmstringbytestreamlength(3) - Linux man page

## Name

**XmStringByteStreamLength** - A function that returns the size of a string

## Synopsis

```
#include <Xm/Xm.h>
unsigned int XmStringByteStreamLength ( string )
        unsigned char   * string ;
( void )
```

## Description

**XmStringByteStreamLength** receives a byte stream format string and returns the size, in bytes, of that stream, including the header. Because of this header information, even a NULL *string* will cause **XmStringByteStreamLength** to return a non-zero value.

*string*

Specifies the byte stream format string.

## Return Values

Returns the size of *string* , including the header.

## Referenced By

**[xmstring](https://linux.die.net/man/3/xmstring)** (3), **[xmstringlength](https://linux.die.net/man/3/xmstringlength)** (3)