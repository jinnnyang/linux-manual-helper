---
title: "xtwarning(3): low-level error handlers - Linux man page"
source: "https://linux.die.net/man/3/xtwarning"
---

# xtwarning(3) - Linux man page

## Name

XtError, XtSetErrorHandler, XtSetWarningHandler, XtWarning - low-level error handlers

## Syntax

void XtError(String *message* );

void XtSetErrorHandler(XtErrorHandler *handler* ):
void XtSetWarningHandler(XtErrorHandler *handler* );
void XtWarning(String *message* );

## Arguments

*message*

Specifies the nonfatal error message that is to be reported.

*handler*

Specifies the new fatal error procedure, which should not return, or the nonfatal error procedure, which usually returns.

*message*

Specifies the message that is to be reported.

## Description

The *XtError* function has been superceded by *XtAppError* .

The *XtSetErrorHandler* function has been superceded by *XtAppSetErrorHandler* .

The *XtSetWarningHandler* function has been superceded by *XtAppSetWarningHandler* .

The *XtWarning* function has been superceded by *XtAppWarning* .

## See Also

**[xtapperror](https://linux.die.net/man/3/xtapperror)** (3) *  
X Toolkit Intrinsics - C Language Interface  
Xlib - C Language X Interface*

## Referenced By

**[xmcomboboxselectitem](https://linux.die.net/man/3/xmcomboboxselectitem)** (3), **[xmcomboboxsetitem](https://linux.die.net/man/3/xmcomboboxsetitem)** (3), **[xmsimplespinboxsetitem](https://linux.die.net/man/3/xmsimplespinboxsetitem)** (3)