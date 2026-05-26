---
title: "xtapplock(3): lock/unlock application context - Linux man page"
source: "https://linux.die.net/man/3/xtapplock"
---

# xtapplock(3) - Linux man page

## Name

XtAppLock, XtAppUnlock - lock and unlock application context

## Syntax

void XtAppLock(XtAppContext *app_context* );

void XtAppUnlock(XtAppContext *app_context* );

## Arguments

*app_context*

: Specifies the application context.

## Description

*XtAppLock* locks the application context including all its related displays and widgets.

*XtAppUnlock* unlocks the application context.

## See Also

*X Toolkit Intrinsics - C Language Interface  
Xlib - C Language X Interface*