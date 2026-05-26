---
title: xtaddcallbacks(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/xtaddcallbacks"
---

# xtaddcallbacks(3) - Linux man page

## Name

XtAddCallback, XtAddCallbacks, XtRemoveCallback, XtRemoveCallbacks, XtRemoveAllCallbacks - add and remove callback procedures

## Syntax

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDoQwXoGgvMp8G6nyotONUo&pixel=true) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQK-GTdOv-UhUr3Wy-bGTCBWG2KbbB9slthTvQT399Ke-fBKhXtHFNFeUDPon7srYobE-1s_3PVmmfyJptzktA54jmA7A)

void XtAddCallback(Widget *w* , String *callback_name* , XtCallbackProc *callback* , XtPointer *client_data* );

void XtAddCallbacks(Widget *w* , String *callback_name* , XtCallbackList *callbacks* );
void XtRemoveCallback(Widget *w* , String *callback_name* , XtCallbackProc *callback* , XtPointer *client_data* );
void XtRemoveCallbacks(Widget *w* , String *callback_name* , XtCallbackList *callbacks* );
void XtRemoveAllCallbacks(Widget *w* , String *callback_name* ,

## Arguments

*callback*

Specifies the callback procedure.

*callbacks*

Specifies the null-terminated list of callback procedures and corresponding client data.
*callback_name*
: Specifies the callback list to which the procedure is to be appended or deleted.

*client_data*
: Specifies the argument that is to be passed to the specified procedure when it is invoked by XtCallbacks or NULL, or the client data to match on the registered callback procedures.

*w*

Specifies the widget.

## Description

The *XtAddCallback* function adds the specified callback procedure to the specified widget's callback list.

The *XtAddCallbacks* add the specified list of callbacks to the specified widget's callback list.

The *XtRemoveCallback* function removes a callback only if both the procedure and the client data match.

The *XtRemoveCallbacks* function removes the specified callback procedures from the specified widget's callback list.

The *XtRemoveAllCallbacks* function removes all the callback procedures from the specified widget's callback list.

## See Also

**[xtcallcallbacks](https://linux.die.net/man/3/xtcallcallbacks)** (3) *  
X Toolkit Intrinsics - C Language Interface  
Xlib - C Language X Interface*