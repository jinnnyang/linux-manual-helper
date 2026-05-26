---
title: xtstringconversionwarning(3) - Linux man page
source: "https://linux.die.net/man/3/xtstringconversionwarning"
---

# xtstringconversionwarning(3) - Linux man page

## Name

XtStringConversionWarning - issue a conversion warning message

## Syntax

void XtStringConversionWarning(String *src* , String *dst_type* );

## Arguments

*src*

Specifies the string that could not be converted.

*dst_type*

Specifies the name of the type to which the string could not be converted.

## Description

The *XtStringConversionWarning* function issues a warning message with name ''conversionError'', type ''string'', class ''XtToolkitError, and the default message string ''Cannot convert " *src* " to type *dst_type* ''.

*XtStringConversionWarning* has been replaced by *XtDisplayStringConversionWarning* .

## See Also

**[xtappaddconverter](https://linux.die.net/man/3/xtappaddconverter)** (3), **XtAppErrorMsg** (3t), **[xtconvert](https://linux.die.net/man/3/xtconvert)** (3), **[xtdisplaystringconversionwarning](https://linux.die.net/man/3/xtdisplaystringconversionwarning)** (3) *  
X Toolkit Intrinsics - C Language Interface  
Xlib - C Language X Interface*