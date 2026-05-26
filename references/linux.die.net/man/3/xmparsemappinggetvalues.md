---
title: xmparsemappinggetvalues(3) - Linux man page
source: "https://linux.die.net/man/3/xmparsemappinggetvalues"
---

# xmparsemappinggetvalues(3) - Linux man page

## Name

**XmParseMappingGetValues** - A compound string function to retrieve attributes of a parse mapping

## Synopsis

```
#include <Xm/Xm.h>
 void XmParseMappingGetValues (
 XmParseMapping parse_mapping ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmParseMappingGetValues** retrieves attributes of an **XmParseMapping** object, using a resource-style argument list. If the **XmNsubstitute** resource is in the *arglist* , the function will allocate space to hold the returned **XmString** value. The application is responsible for managing this allocated space. The application can recover the allocated space by calling **XmStringFree** .

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of **XmParseMapping** and its associated resources, see **[xmparsemapping](https://linux.die.net/man/3/xmparsemapping)** (3).

## Related

**[xmparsemapping](https://linux.die.net/man/3/xmparsemapping)** (3), **[xmparsemappingcreate](https://linux.die.net/man/3/xmparsemappingcreate)** (3), **[xmparsemappingfree](https://linux.die.net/man/3/xmparsemappingfree)** (3), **[xmparsemappingsetvalues](https://linux.die.net/man/3/xmparsemappingsetvalues)** (3), **[xmparsetable](https://linux.die.net/man/3/xmparsetable)** (3), and **[xmstring](https://linux.die.net/man/3/xmstring)** (3).