---
title: "xtmapwidget(3): map/unmap widgets - Linux man pagetemu"
source: "https://linux.die.net/man/3/xtmapwidget"
---

# xtmapwidget(3) - Linux man page

## Name

XtMapWidget, XtSetMappedWhenManaged, XtUnmapWidget - map and unmap widgets

## Syntax

int XtMapWidget(Widget *w* );

void XtSetMappedWhenManaged(Widget *w* , Boolean *map_when_managed* );
int XtUnmapWidget(Widget *w* );

## Arguments

*map_when_managed*

: Specifies a Boolean value that indicates the new value of the map_when_managed field.

*w*

Specifies the widget.

## Description

If the widget is realized and managed and if the new value of map_when_managed is *True* , *XtSetMappedWhenManaged* maps the window. If the widget is realized and managed and if the new value of map_when_managed is *False* , it unmaps the window. *XtSetMappedWhenManaged* is a convenience function that is equivalent to (but slightly faster than) calling *XtSetValues* and setting the new value for the mappedWhenManaged resource. As an alternative to using *XtSetMappedWhenManaged* to control mapping, a client may set mapped_when_managed to *False* and use *XtMapWidget* and *XtUnmapWidget* explicitly.

## See Also

**[xtmanagechildren](https://linux.die.net/man/3/xtmanagechildren)** (3) *  
X Toolkit Intrinsics - C Language Interface  
Xlib - C Language X Interface*

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESENaNff2Asv_ieckCdUX-FrY&pixel=true) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/f2215851-fa6e-469a-afe2-80f4d8f186b9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f2215851-fa6e-469a-afe2-80f4d8f186b9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQh69Cmkr5ysXkdNCFLxvxoMWQg_E4rkzTMPIT7Dq_PXsVlDA1WL6Kt2bF74dly8z9Bovvz9d6jesTRj-INdmKwZ8jptg)