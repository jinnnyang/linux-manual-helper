---
title: xtappaddworkproc(3) - Linux man page
source: "https://linux.die.net/man/3/xtappaddworkproc"
---

# xtappaddworkproc(3) - Linux man page

## Name

XtAppAddWorkProc, XtRemoveWorkProc - Add and remove background processing procedures

## Syntax

XtWorkProcId XtAppAddWorkProc(XtAppContext *app_context* , XtWorkProc *proc* , XtPointer *client_data* );

void XtRemoveWorkProc(XtWorkProcId *id* );

## Arguments

*app_context*

: Specifies the application context that identifies the application.

*client_data*
: Specifies the argument that is to be passed to the specified procedure when it is called.

*proc*

Specifies the procedure that is.

*id*

Specifies which work procedure to remove.

## Description

The *XtAppAddWorkProc* function adds the specified work procedure for the application identified by app_context.

The *XtRemoveWorkProc* function explicitly removes the specified background work procedure.

## See Also

**[xtappnextevent](https://linux.die.net/man/3/xtappnextevent)** (3) *  
X Toolkit Intrinsics - C Language Interface  
Xlib - C Language X Interface*

## Referenced By

**[xtaddworkproc](https://linux.die.net/man/3/xtaddworkproc)** (3), **[xtappaddsignal](https://linux.die.net/man/3/xtappaddsignal)** (3)