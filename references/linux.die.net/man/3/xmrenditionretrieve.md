---
title: xmrenditionretrieve(3) - Linux man page
source: "https://linux.die.net/man/3/xmrenditionretrieve"
---

# xmrenditionretrieve(3) - Linux man page

## Name

**XmRenditionRetrieve** - A convenience function that retrieves rendition resources

## Synopsis

```
#include <Xm/Xm.h>
 void XmRenditionRetrieve (
 XmRendition rendition ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmRenditionRetrieve** extracts values for the given resources ( *arglist* ) from the specified rendition. Note that the function returns the actual values of the resources, not copies. Therefore it is necessary to copy before modifying any resource whose value is an address. This will include such resources as **XmNfontName** , **XmNfont** , and **XmNtabList** .

*rendition*

Specifies the rendition.

*arglist*

Specifies the argument list.

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* ).

## Related

**[xmrendition](https://linux.die.net/man/3/xmrendition)** (3) and **[xmtablistcopy](https://linux.die.net/man/3/xmtablistcopy)** (3).