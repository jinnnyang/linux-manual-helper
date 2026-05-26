---
title: xtcreateapplicationshell(3) - Linux man page
source: "https://linux.die.net/man/3/xtcreateapplicationshell"
---

# xtcreateapplicationshell(3) - Linux man page

## Name

XtCreateApplicationShell - create top-level widget instance

## Syntax

Widget XtCreateApplicationShell(String *name* , WidgetClass *widget_class* , ArgList *args* , Cardinal *num_args* );

## Arguments

*name*

Specifies the name of the shell.

*args*

Specifies the argument list to override any other resource specifications.

*num_args*

Specifies the number of arguments in the argument list.

## Description

The procedure *XtCreateApplicationShell* calls *XtAppCreateShell* with the *application* NULL, the application class passed to *XtInitialize* , and the default application context created by *XtInitialize* . This routine has been replaced by *XtAppCreateShell* .

## See Also

**[xtappcreateshell](https://linux.die.net/man/3/xtappcreateshell)** (3) *  
X Toolkit Intrinsics - C Language Interface  
Xlib - C Language X Interface*