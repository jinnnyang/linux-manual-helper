---
title: dmxgetinputattributes(3) - Linux man pageTemu
source: "https://linux.die.net/man/3/dmxgetinputattributes"
---

# dmxgetinputattributes(3) - Linux man page

## Name

DMXGetInputAttributes - determine input device attributes

## Synopsis

**#include <X11/extensions/dmxext.h>**

```
Bool DMXGetInputAttributes(Display *dpy,                           int
id,                           DMXInputAttributes *attr);
```

## Description

**DMXGetInputAttributes()** returns information about the input device specified with *id* . This information cannot be obtained from the ***[xlistinputdevices](https://linux.die.net/man/3/xlistinputdevices)** (3)* call. *id* is the same as that used by the ***[xlistinputdevices](https://linux.die.net/man/3/xlistinputdevices)** (3)* call, and must be in the range 0 to one less than the value returned by *****[dmxgetinputcount](https://linux.die.net/man/3/dmxgetinputcount)** (3)*** , inclusive.

The **DMXInputAttributes** structure is:

```
typedef struct {
    DMXInputEnum inputType;
    int          physicalScreen;
    int          physicalId;
    Bool         isCore;
    Bool         sendsCore;
    const char   *name;
    Bool         detached;
} DMXInputAttributes;
```

The value of *inputType* will always be valid, and will have one of the following values, depending on the type of input: **DMXLocalInputType ", " DMXConsoleInputType ", or" DMXBackendInputType .**

For local devices, all other fields returned, except *isCore* " and " sendsCore , are invalid.

For console devices, *physicalScreen* " and " physicalID will be invalid, and *name* will return the name of the X server on which the console window is displayed.

For back-end devices, *physicalScreen* will identify the back-end display and can be used as an argument to ***[dmxgetscreenattributes](https://linux.die.net/man/3/dmxgetscreenattributes)** (3)* to obtain more information; *physicalId* will be the XInput device id on the back-end X server; and *name* will be invalid (since it does not provide any additional information that cannot be obtained with ***[dmxgetscreenattributes](https://linux.die.net/man/3/dmxgetscreenattributes)** (3)* ).

If *isCore* is **True** , then this device is active as a true core input device and will send core events. If **sendsCore** is True, then this device is an XInput extension device, but sends core events *instead* of extension events. This behavior is different from that of XFree86 or Xorg, where XInput extension devices may send *both* extension events and core events.

If *detached* is True, then this device has been detached and is no longer producing input events. The device may be reattached using ***[dmxaddinput](https://linux.die.net/man/3/dmxaddinput)** (3)* .

## Return Value

**DMXGetInputAttributes()** returns **True** unless there is a protocol error.

**DMXGetInputAttributes()** can generate **BadValue** (if the value of *id* is out of range).

## See Also

***[dmxgetinputcount](https://linux.die.net/man/3/dmxgetinputcount)** (3)* , ***[xlistinputdevices](https://linux.die.net/man/3/xlistinputdevices)** (3)* , ***[dmxgetscreenattributes](https://linux.die.net/man/3/dmxgetscreenattributes)** (3)* , ***[dmxaddinput](https://linux.die.net/man/3/dmxaddinput)** (3)* , ***[dmx](https://linux.die.net/man/3/dmx)** (3)* , ***[xdmx](https://linux.die.net/man/1/xdmx)** (1)* '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEBzMJwSbWwbJiSqDuuPkdk8&pixel=true) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRqv2W3lHCC_rO6rWHWd6Ng5me_zaWpxPKsuB5xles21a_-Hm35q2ZA5NSAdNm69olH6xq2TBoVOF8hlGrfbn3e6o99Gg)