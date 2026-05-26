---
title: aiptek(4) - Linux man pagetemu
source: "https://linux.die.net/man/4/aiptek"
---

# aiptek(4) - Linux man page

## Name

aiptek - Aiptek USB Digital Tablet Input Driver for Linux

## Synopsis

```
Section InputDevice  Identifier idevname  Driver aiptek  Option Device
  devpath  ...
EndSection
```

## Description

**aiptek** is an Xorg input driver for Aiptek HyperPen USB-based tablet devices. This driver only supports the USB protocol, and only under Linux; for RS-232C-based HyperPens, please see the *"hyperpen"* driver.

The **aiptek** driver functions as a pointer input device, and may be used as the X server's core pointer.

## Supported Hardware

This driver supports the Aiptek HyperPen 4000U, 5000U, 6000U, 8000U and 12000U USB-based input tablet on some Linux platforms.

## Configuration Details

Please refer to ***[xorg.conf](https://linux.die.net/man/5/xorg.conf)** (5)* for general configuration details and for options that can be used with all input drivers. This section only covers configuration details specific to this driver.

Multiple instances of the Aiptek devices can cohabit. It can be useful to define multiple devices with different active zones. Each device supports the following entries:

> **Option *"Type" "stylus"|"eraser"|"cursor"***
> : sets the type of tool the device represent. This option is mandatory.
> 
> **Option *"Device" "path"***
> : sets the path to the special file which represents serial line where the tablet is plugged. You have to specify it for each subsection with the same value if you want to have multiple devices with the same tablet. This option is mandatory.
> 
> **Option *"USB" "on"***
> : specifies that you are using the USB bus to communicate with your tablet. This setting is mandatory, as USB is the only protocol supported by this driver.
> 
> **Option *"DeviceName" "name"***
> : sets the name of the X device.
> 
> **Option *"Mode" "Relative"|"Absolute"***
> : sets the mode of the device.
> 
> **Option *"HistorySize" "number"***
> : sets the motion history size. By default the value is zero.
> 
> **Option *"AlwaysCore" "on"***
> : enables the sharing of the core pointer. When this feature is enabled, the device will take control of the core pointer (and thus will emit core events) and at the same time will be able, when asked so, to report extended events. You can use the last available integer feedback to control this feature. When the value of the feedback is zero, the feature is disabled. The feature is enabled for any other value.
> 
> **Option *"XTop" "number"***
> : First of three sets of parameters to set the active zone. This sets the X coordinate of the top corner of the active zone. *"TopX"* is a synonym.
> 
> **Option *"YTop" "number"***
> : First of three sets of parameters to set the active zone. This sets the Y coordinate of the top corner of the active zone. *"TopY"* is a synonym.
> 
> **Option *"XBottom" "Inumber"***
> : First of three sets of parameters to set the active zone. This sets the X coordinate of the bottom corner of the active zone. *"BottomX"* is a synonym.
> 
> **Option *"YBottom" "number"***
> : First of three sets of parameters to set the active zone. This sets the Y coordinate of the bottom corner of the active zone. *"BottomY"* is a synonym.
> 
> **Option *"XMax" "number"***
> : Second of three sets of parameters to set the active zone. This sets the the X coordinate of the bottom corner of the active zone. The Top X corner's coordinate is fixed at 0. *"MaxX"* is a synonym.
> 
> **Option *"YMax" "number"***
> : Second of three sets of parameters to set the active zone. This sets the the Y coordinate of the bottom corner of the active zone. The Top Y corner's coordinate is fixed at 0. *"MaxY"* is a synonym.
> 
> **Option *"XOffset" "number"***
> : Third of three sets of parameters to set the active zone. This sets the X coordinate of the top corner of the active zone. *"OffsetX"* is a synonym.
> 
> **Option *"YOffset" "number"***
> : Third of three sets of parameters to set the active zone. This sets the Y coordinate of the top corner of the active zone. *"OffsetY"* is a synonym.
> 
> **Option *"XSize" "number"***
> : Third of three sets of parameters to set the active zone. This sets the X coordinate of the bottom corner of the active zone. Unlike others, this parameter is expressed in *relative* coordinates from the *"XOffset"* parameter. *"XSize"* is a synonym.
> 
> **Option *"YSize" "number"***
> : Third of three sets of parameters to set the active zone. This sets the Y coordinate of the bottom corner of the active zone. Unlike others, this parameter is expressed in *relative* coordinates from the *"YOffset"* parameter. *"YSize"* is a synonym.
> 
> **Option *"ZMin" "number"***
> : Minimum pressure reading that will be accepted from the Stylus tool. *"MinZ* " is a synonym.
> 
> **Option *"ZMax" "number"***
> : Maximum pressure reading that will be accepted from the Stylus tool. *"MaxZ* " is a synonym.
> 
> **Option *"XThreshold" "number"***
> : Minimal change in X coordinate position that will be accepted as data input. *"ThresholdX"* is a synonym.
> 
> **Option *"YThreshold" "number"***
> : Minimal change in Y coordinate position that will be accepted as data input. *"ThresholdY"* is a synonym.
> 
> **Option *"ZThreshold" "number"***
> : Minimal change in pressure reading that will be accepted as data input. *"ThresholdZ"* is a synonym.
> 
> **Option *"InvX" "on"***
> : Inverts X coordinate reports. *"XInv"* is a synonym.
> 
> **Option *"InvY" "on"***
> : Inverts Y coordinate reports. *"YInv"* is a synonym.
> 
> **Option *"Pressure" "soft"|"hard"|"linear"***
> : Pressure reports either delivered in linearly incremental values (default), or perturbed by one of two log-linear algorithms ( *"soft"* or *"hard"* .)
> 
> **Option *"KeepShape" "on"***
> : When this option is enabled, the active zone begins according to TopX and TopY. The bottom corner is adjusted to keep the ratio width/height of the active zone the same as the screen while maximizing the area described by the active area set of parameters, XTop/YTop/XBottom/YBottom, XMax/YMax, or XOffset/YOffset/XSize/YSize.
> 
> **Option *"DebugLevel" number***
> : sets the level of debugging info reported.

This driver is currently Linux specific.

## See Also

***[xorg](https://linux.die.net/man/1/xorg)** (1)* , ***[xorg.conf](https://linux.die.net/man/5/xorg.conf)** (5)* , ***[xserver](https://linux.die.net/man/1/xserver)** (1)* , ***[x](https://linux.die.net/man/7/x)** (7)* , ***hyperpen** (4)* .

## Authors

Bryan W. Headley <[bheadley@earthlink.net](mailto:bheadley@earthlink.net)>

## Project Page

[http://aiptektablet.sourceforge.net](http://aiptektablet.sourceforge.net/) tracks ongoing development of this driver, the Linux kernel driver, and a GUI front-end application that works in concert with the above. '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDTWsk7lzFks9-TG-T_d4JE&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTBNXBlQAotNgpQW2465A3NxOcgvKU3E0L4iLsSXb2eWNDiGB-H1t0NO-zZ0tvDNPcMJfezWvWEISu1__rLuW06FD5h-w)