---
title: xmparsemappingfree(3) - Linux man page
source: "https://linux.die.net/man/3/xmparsemappingfree"
---

# xmparsemappingfree(3) - Linux man page

## Name

**XmParseMappingFree** - A compound string function to free a parse mapping

## Synopsis

```
#include <Xm/Xm.h>
 void XmParseMappingFree (
 XmParseMapping parse_mapping );
```

## Description

**XmParseMappingFree** recovers memory used by an **XmParseMapping** .

*parse_mapping*
: Specifies the parse mapping to be freed

## Related

**[xmparsemapping](https://linux.die.net/man/3/xmparsemapping)** (3), **[xmparsemappingcreate](https://linux.die.net/man/3/xmparsemappingcreate)** (3), **[xmparsemappinggetvalues](https://linux.die.net/man/3/xmparsemappinggetvalues)** (3), **[xmparsemappingsetvalues](https://linux.die.net/man/3/xmparsemappingsetvalues)** (3), **[xmparsetable](https://linux.die.net/man/3/xmparsetable)** (3), and **[xmstring](https://linux.die.net/man/3/xmstring)** (3).