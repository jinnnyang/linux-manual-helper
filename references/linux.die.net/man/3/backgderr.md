---
title: backgderr(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/backgderr"
---

# backgderr(3) - Linux man page

## Name

Tcl_BackgroundError - report Tcl error that occurred in background processing

## Synopsis

```
#include <tcl.h>

Tcl_BackgroundError ( interp )
```

## Arguments

Tcl_Interp **interp* (in)

Interpreter in which the error occurred.

_________________________________________________________________

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEEb5WP0EA_hiOpLHfL3SY-M&pixel=true) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTecyV06JOBQyRwip8ONhk60qXI2oQuZxY_0BUxEFoFFY0PgAdVV9VLPX9LdCK7uZG8T-m3hlfLVhNcRQOmZmGUk2Ezqw)

This procedure is typically invoked when a Tcl error occurs during ''background processing'' such as executing an event handler. When such an error occurs, the error condition is reported to Tcl or to a widget or some other C code, and there is not usually any obvious way for that code to report the error to the user. In these cases the code calls **Tcl_BackgroundError** with an *interp* argument identifying the interpreter in which the error occurred. At the time **Tcl_BackgroundError** is invoked, the interpreter's result is expected to contain an error message. **Tcl_BackgroundError** will invoke the **bgerror** Tcl command to report the error in an application-specific fashion. If no **bgerror** command exists, or if it returns with an error condition, then **Tcl_BackgroundError** reports the error itself by printing a message on the standard error file.

**Tcl_BackgroundError** does not invoke **bgerror** immediately because this could potentially interfere with scripts that are in process at the time the error occurred. Instead, it invokes **bgerror** later as an idle callback. **Tcl_BackgroundError** saves the values of the **errorInfo** and **errorCode** variables and restores these values just before invoking **bgerror** .

It is possible for many background errors to accumulate before **bgerror** is invoked. When this happens, each of the errors is processed in order. However, if **bgerror** returns a break exception, then all remaining error reports for the interpreter are skipped.

## Keywords

background, bgerror, error