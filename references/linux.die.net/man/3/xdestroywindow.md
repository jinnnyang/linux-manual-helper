---
title: "xdestroywindow(3): destroy windows - Linux man pagetemutemu"
source: "https://linux.die.net/man/3/xdestroywindow"
---

# xdestroywindow(3) - Linux man page

## Name

XDestroyWindow, XDestroySubwindows - destroy windows

## Syntax

int XDestroyWindow(Display * *display* , Window *w* );

int XDestroySubwindows(Display * *display* , Window *w* );

## Arguments

*display*

Specifies the connection to the X server.

*w*

Specifies the window.

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEOqIQYAVpfGRC423A0_yDY0&pixel=true) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/ce05a21b5e54419d92b5154c020d5473-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/ce05a21b5e54419d92b5154c020d5473-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSMtzaI4XLXI5PhWdkS8rJB3O0NhfneKitCdwmCUgRdVLFTDWawL-0cXVAmzF9gOa-p6tMbaYfmGUesG2Na7v4ilPAsHw)

The *XDestroyWindow* function destroys the specified window as well as all of its subwindows and causes the X server to generate a *DestroyNotify* event for each window. The window should never be referenced again. If the window specified by the w argument is mapped, it is unmapped automatically. The ordering of the *DestroyNotify* events is such that for any given window being destroyed, *DestroyNotify* is generated on any inferiors of the window before being generated on the window itself. The ordering among siblings and across subhierarchies is not otherwise constrained. If the window you specified is a root window, no windows are destroyed. Destroying a mapped window will generate *Expose* events on other windows that were obscured by the window being destroyed.

*XDestroyWindow* can generate a *BadWindow* error.

The *XDestroySubwindows* function destroys all inferior windows of the specified window, in bottom-to-top stacking order. It causes the X server to generate a *DestroyNotify* event for each window. If any mapped subwindows were actually destroyed, *XDestroySubwindows* causes the X server to generate *Expose* events on the specified window. This is much more efficient than deleting many windows one at a time because much of the work need be performed only once for all of the windows, rather than for each window. The subwindows should never be referenced again.

*XDestroySubwindows* can generate a *BadWindow* error.

## Diagnostics

*BadWindow*

A value for a Window argument does not name a defined Window.

## See Also

**[xchangewindowattributes](https://linux.die.net/man/3/xchangewindowattributes)** (3), **[xconfigurewindow](https://linux.die.net/man/3/xconfigurewindow)** (3), **[xcreatewindow](https://linux.die.net/man/3/xcreatewindow)** (3), **[xmapwindow](https://linux.die.net/man/3/xmapwindow)** (3), **[xraisewindow](https://linux.die.net/man/3/xraisewindow)** (3), **[xunmapwindow](https://linux.die.net/man/3/xunmapwindow)** (3) *  
Xlib - C Language X Interface*

## Referenced By

**[xwithdrawwindow](https://linux.die.net/man/3/xwithdrawwindow)** (3) '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEOqIQYAVpfGRC423A0_yDY0&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQcvNcLS83hWabmVlHHJmdNs2R5zBH5TkM7UfvjFzeg3lbfP1LOFny6KrcNy_VrSiHJFYdAxcx5rIj9hwKV6a0TiKVWwQ)