---
title: xdbeallocatebackbuffername(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/xdbeallocatebackbuffername"
---

# xdbeallocatebackbuffername(3) - Linux man page

## Name

XdbeAllocateBackBufferName - allocates a DBE buffer.

## Synopsis

#include <X11/extensions/Xdbe.h>

XdbeBackBuffer XdbeAllocateBackBufferName( Display *dpy,  
Window window,  
XdbeSwapAction swap_action)

## Description

This function returns a drawable ID used to refer to the back buffer of the specified window. The swap_action is a hint to indicate the swap action that will likely be used in subsequent calls to **XdbeSwapBuffers().** The actual swap action used in calls to **XdbeSwapBuffers()** does not have to be the same as the swap_action passed to this function, though clients are encouraged to provide accurate information whenever possible.

## Errors

BadAlloc
BadIDChoice
BadMatch
: The specified window is not an InputOutput window or its visual does not support DBE.

BadValue
: An invalid swap action was specified.

BadWindow
: An invalid window was specified.

## See Also

DBE, *XdbeBeginIdiom(), XdbeDeallocateBackBufferName(), XdbeEndIdiom(), XdbeFreeVisualInfo(), XdbeGetBackBufferAttributes(), XdbeGetVisualInfo(), XdbeQueryExtension(), XdbeSwapBuffers().* '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEE5JX6I1r_QQi-5uxXI6ka0&pixel=true) ![https://img.kwcdn.com/local-goods-image-g/2013f770000/64f697ea-80b9-44a4-a02c-5e846cb699b4_5184x5184.jpeg.format.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-goods-image-g/2013f770000/64f697ea-80b9-44a4-a02c-5e846cb699b4_5184x5184.jpeg.format.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-goods-image-g/2013f776f78/77e96b43-57cf-43de-a5ac-05a26638da18_5184x5184.jpeg.format.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-goods-image-g/2013f776f78/77e96b43-57cf-43de-a5ac-05a26638da18_5184x5184.jpeg.format.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)