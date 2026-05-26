---
title: dpmsenable(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/dpmsenable"
---

# dpmsenable(3) - Linux man page

## Name

DPMSEnable - enables DPMS on the specified display

## Synopsis

```
cc  [  flag  ... ]  file  ... - lXext  [  library  ... ]
#include <X11/extensions/dpms.h>

 Status DPMSEnable  ( Display * display  );
```

## Arguments

*display*

: Specifies the connection to the X server

## Description

The *DPMSEnable* function enables Display Power Management Signaling (DPMS) on the specified *display.* When DPMS is enabled, DPMS will use the currently saved timeout values. It will trigger the appropriate DPMS power level based on the timeout values. Refer to *DPMSSetTimeouts.* All physical screens are affected by *DPMSEnable* at the same time.

If *DPMSEnable* is invoked on a display which has DPMS already enabled, or on a display which does not support DPMS, no change is made and no error is returned.

## Return Values

TRUE

The *DPMSEnable* function always returns TRUE.

## See Also

**[dpmscapable](https://linux.die.net/man/3/dpmscapable)** (3), **[dpmsdisable](https://linux.die.net/man/3/dpmsdisable)** (3), **[dpmsgettimeouts](https://linux.die.net/man/3/dpmsgettimeouts)** (3), **[dpmssettimeouts](https://linux.die.net/man/3/dpmssettimeouts)** (3)

## Referenced By

**[dpmsinfo](https://linux.die.net/man/3/dpmsinfo)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEAg8gJ4MrnyLtNWgCk3o2fk&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQmZ2klTLgMFDoJsIrSzkvVjvUL-UqVEV6qjgeB9JWH8h7lS4yPEUJRKrwYY0bxMa57merut6RIYwRwDp2l2IxUVdYlOQ)