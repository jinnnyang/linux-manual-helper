---
title: xvselectvideonotify(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/xvselectvideonotify"
---

# xvselectvideonotify(3) - Linux man page

## Name

XvSelectVideoNotify - enable or disable VideoNotify events

## Synopsis

**#include <X11/extensions/Xvlib.h>**

```
int XvSelectVideoNotify(Display *dpy, Drawable drawable, Bool onoff);
```

## Arguments

*dpy*
: Specifies the connection to the X server.

*drawable*
: Defines the drawable in which video activity is to be reported.

*onoff*
: Selects whether video notification is enabled or disabled.

## Description

***XvSelectVideoNotify** (3)* enables or disables ***[xvvideonotify](https://linux.die.net/man/3/xvvideonotify)** (3)* events to be reported for video activity in a drawable.

## Return Values

[Success]
: Returned if ***XvSelectVideoNotify** (3)* completed successfully.

[XvBadExtension]
: Returned if the Xv extension is unavailable.

[XvBadAlloc]
: Returned if ***XvSelectVideoNotify** (3)* failed to allocate memory to process the request.

## Diagnostics

[BadDrawable]
: Generated if the requested drawable does not exist.

## See Also

***[xvvideonotify](https://linux.die.net/man/3/xvvideonotify)** (3)*

## Referenced By

**[xv](https://linux.die.net/man/3/xv)** (3), **[xvsetportattribute](https://linux.die.net/man/3/xvsetportattribute)** (3) '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDqgrUL_wv5gYegTkMUuMb8&pixel=true) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/03d7f919-d20e-426d-991a-2b4a834e2d24.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/03d7f919-d20e-426d-991a-2b4a834e2d24.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)