---
title: xmstringfree(3) - Linux man page
source: "https://linux.die.net/man/3/xmstringfree"
---

# xmstringfree(3) - Linux man page

## Name

**XmStringFree** - A compound string function that conditionally deallocates memory

## Synopsis

```
#include <Xm/Xm.h>
 void XmStringFree (
 XmString string );
```

## Description

**XmStringFree** conditionally recovers memory used by a compound string. Applications should call **XmStringFree** when the application no longer needs *string* .

*string*

Specifies the compound string to be freed

## Related

**[xmstringcreate](https://linux.die.net/man/3/xmstringcreate)** (3).

## Referenced By

**[xmcvtbytestreamtoxmstring](https://linux.die.net/man/3/xmcvtbytestreamtoxmstring)** (3), **[xmstring](https://linux.die.net/man/3/xmstring)** (3), **[xmstringcomponentcreate](https://linux.die.net/man/3/xmstringcomponentcreate)** (3), **[xmstringconcat](https://linux.die.net/man/3/xmstringconcat)** (3), **[xmstringconcatandfree](https://linux.die.net/man/3/xmstringconcatandfree)** (3), **[xmstringcopy](https://linux.die.net/man/3/xmstringcopy)** (3), **[xmstringgenerate](https://linux.die.net/man/3/xmstringgenerate)** (3), **[xmstringnconcat](https://linux.die.net/man/3/xmstringnconcat)** (3), **[xmstringncopy](https://linux.die.net/man/3/xmstringncopy)** (3), **[xmstringparsetext](https://linux.die.net/man/3/xmstringparsetext)** (3), **[xmstringtableparsestringarray](https://linux.die.net/man/3/xmstringtableparsestringarray)** (3), **[xmstringtabletoxmstring](https://linux.die.net/man/3/xmstringtabletoxmstring)** (3)