---
title: "xtappgetexitflag(3): thread support functions - Linux man page"
source: "https://linux.die.net/man/3/xtappgetexitflag"
---

# xtappgetexitflag(3) - Linux man page

## Name

XtAppSetExitFlag, XtAppGetExitFlag - thread support functions

## Syntax

void XtAppSetExitFlag(XtAppContext *app_context* );

Boolean XtAppGetExitFlag(XtAppContext *app_context* );

## Arguments

*app_context*

: Specifies the application context.

## Description

To indicate that an application context should exit, use *XtAppSetExitFlag* .

To test the exit status of an application context, use *XtAppGetExitFlag* .

## See Also

*X Toolkit Intrinsics - C Language Interface  
Xlib - C Language X Interface*