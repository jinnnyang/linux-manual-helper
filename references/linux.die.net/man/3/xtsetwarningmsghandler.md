---
title: xtsetwarningmsghandler(3) - Linux man page
source: "https://linux.die.net/man/3/xtsetwarningmsghandler"
---

# xtsetwarningmsghandler(3) - Linux man page

## Name

XtErrorMsg, XtSetErrorMsgHandler, XtWarningMsg, XtSetWarningMsgHandler - high-level error handlers

## Syntax

void XtErrorMsg(String *name* , String *type* , String *class* , String *default* , String * *params* , Cardinal * *num_params* );

void XtSetErrorMsgHandler(XtErrorMsgHandler *msg_handler* );
void XtSetWarningMsgHandler(XtErrorMsgHandler *msg_handler* );
void XtWarningMsg(String *name* , String *type* , String *class* , String *default* , String * *params* , Cardinal * *num_params* );

## Arguments

*class*

Specifies the resource class.

*default*

Specifies the default message to use.

*name*

Specifies the general kind of error.

*type*

Specifies the detailed name of the error.
*msg_handler*
: Specifies the new fatal error procedure, which should not return or the nonfatal error procedure, which usually returns.

*num_params*
: Specifies the number of values in the parameter list.

*params*

Specifies a pointer to a list of values to be stored in the message.

## Description

The *XtErrorMsg* function has been superceded by *XtAppErrorMsg* .

The *XtSetErrorMsgHandler* function has been superceded by *XtAppSetErrorMsgHandler* .

The *XtSetWarningMsgHandler* function has been superceded by *XtAppSetWarningMsgHandler* .

The *XtWarningMsg* function has been superceded by *XtAppWarningMsg*

## See Also

**[xtapperrormsg](https://linux.die.net/man/3/xtapperrormsg)** (3) *  
X Toolkit Intrinsics - C Language Interface  
Xlib - C Language X Interface*