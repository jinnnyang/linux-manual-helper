---
title: xmdirectionmatchpartial(3) - Linux man page
source: "https://linux.die.net/man/3/xmdirectionmatchpartial"
---

# xmdirectionmatchpartial(3) - Linux man page

## Name

**XmDirectionMatchPartial** - A function that checks for a specified direction component

## Synopsis

```
#include <Xm/Xm.h>
Boolean XmDirectionMatchPartial ( d1, d2, dmask )
        XmDirection      d1 ;
        XmDirection      d2 ;
        XmDirection      dmask ;
( void )
```

## Description

**XmDirectionMatchPartial** compares *d1* and *d2* along the direction component specified by *dmask* . For example, if *dmask* equals **XmVERTICAL_MASK** , then the function will compare only the vertical components of *d1* and *d2* .

*d1*

Specifies an **XmDirection** value to check.

*d2*

Specifies an **XmDirection** value to check.

*dmask*

Specifies the direction component along which *d1* and *d2* are to be checked. Appropriate values for *dmask* are **XmHORIZONTAL_MASK** , **XmVERTICAL_MASK** , and **XmPRECEDENCE_MASK** .

## Return Values

Returns True if the *d1* and *d2* match in the component specified by *dmask* ; otherwise, returns False.

## Related Information

**[xmdirection](https://linux.die.net/man/3/xmdirection)** (3), **[xmdirectionmatch](https://linux.die.net/man/3/xmdirectionmatch)** (3), **[xmdirectiontostringdirection](https://linux.die.net/man/3/xmdirectiontostringdirection)** (3), **[xmstringdirection](https://linux.die.net/man/3/xmstringdirection)** (3), and **[xmstringdirectiontodirection](https://linux.die.net/man/3/xmstringdirectiontodirection)** (3).