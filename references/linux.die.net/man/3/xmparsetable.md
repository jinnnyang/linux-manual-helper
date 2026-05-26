---
title: xmparsetable(3) - Linux man page
source: "https://linux.die.net/man/3/xmparsetable"
---

# xmparsetable(3) - Linux man page

## Name

**XmParseTable** - Data type for a compound string parse table

## Synopsis

```
#include <Xm/Xm.h>
```

## Description

**XmParseTable** is the data type for an array of parse mappings (objects of type **XmParseMapping** ).

A parse table is used by some routines that parse and unparse compound strings. The table is an ordered list of parse mappings. A parsing routine that uses a parse table scans the input text and searches the parse mappings, in order, for one containing a pattern that matches the input text. The matching parse mapping supplies a compound string to be included in the compound string under construction.

An unparsing routine that uses a parse table searches the parse mappings, in order, for one containing a compound string that matches the input compound string. The unparsing routine can then include the parse mapping's text pattern in the output text under construction.

## Related

**[xmparsemapping](https://linux.die.net/man/3/xmparsemapping)** (3), **[xmparsetablefree](https://linux.die.net/man/3/xmparsetablefree)** (3), and **[xmstring](https://linux.die.net/man/3/xmstring)** (3).

## Referenced By

**[xmparsemappingcreate](https://linux.die.net/man/3/xmparsemappingcreate)** (3), **[xmparsemappingfree](https://linux.die.net/man/3/xmparsemappingfree)** (3), **[xmparsemappinggetvalues](https://linux.die.net/man/3/xmparsemappinggetvalues)** (3), **[xmparsemappingsetvalues](https://linux.die.net/man/3/xmparsemappingsetvalues)** (3), **[xmstringparsetext](https://linux.die.net/man/3/xmstringparsetext)** (3), **[xmstringunparse](https://linux.die.net/man/3/xmstringunparse)** (3)