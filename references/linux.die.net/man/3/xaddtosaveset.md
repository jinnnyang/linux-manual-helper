---
title: "xaddtosaveset(3): change client's save set - Linux man pagetemu"
source: "https://linux.die.net/man/3/xaddtosaveset"
---

# xaddtosaveset(3) - Linux man page

## Name

XChangeSaveSet, XAddToSaveSet, XRemoveFromSaveSet - change a client's save set

## Syntax

int XChangeSaveSet(Display * *display* , Window *w* , int *change_mode* );

int XAddToSaveSet(Display * *display* , Window *w* );
int XRemoveFromSaveSet(Display * *display* , Window *w* );

## Arguments

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEEldHZ35pwTp3qOymz_9oRo&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/babc11714b7540ab98936611467c5392-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/babc11714b7540ab98936611467c5392-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

*change_mode*

: Specifies the mode. You can pass *SetModeInsert* or *SetModeDelete* .

*display*

Specifies the connection to the X server.

*w*

Specifies the window that you want to add or delete from the client's save-set.

## Description

Depending on the specified mode, *XChangeSaveSet* either inserts or deletes the specified window from the client's save-set. The specified window must have been created by some other client, or a *BadMatch* error results.

*XChangeSaveSet* can generate *BadMatch* , *BadValue* , and *BadWindow* errors.

The *XAddToSaveSet* function adds the specified window to the client's save-set. The specified window must have been created by some other client, or a *BadMatch* error results.

*XAddToSaveSet* can generate *BadMatch* and *BadWindow* errors.

The *XRemoveFromSaveSet* function removes the specified window from the client's save-set. The specified window must have been created by some other client, or a *BadMatch* error results.

*XRemoveFromSaveSet* can generate *BadMatch* and *BadWindow* errors.

## Diagnostics

*BadMatch*

Some argument or pair of arguments has the correct type and range but fails to match in some other way required by the request.

*BadValue*

Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.

*BadWindow*

A value for a Window argument does not name a defined Window.

## See Also

**[xreparentwindow](https://linux.die.net/man/3/xreparentwindow)** (3) *  
Xlib - C Language X Interface*