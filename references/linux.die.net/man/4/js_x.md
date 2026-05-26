---
title: "js_x(4): JamStudio input driver - Linux man page"
source: "https://linux.die.net/man/4/js_x"
---

# js_x(4) - Linux man page

## Name

js_x - JamStudio input driver

## Synopsis

```
Section InputDevice  Identifier devname  Driver js_x  Option Device   devpath
 Option MaxX  int  Option MaxY  int  Option MinX  int  Option MinY  int
 Option PressMax  int  Option PressMin  int  Option PressDiv  intEndSection
```

## Description

**js_x** is an Xorg input driver for JamStudio devices.

The **js_x** driver functions as a pointer input device, and may be used as the X server's core pointer.

## Supported Hardware

This driver supports the KB-Gear JamStudio pentablet. This X-Input driver should work on any OS supporting the hiddev raw USB HID driver.

## Configuration Details

Please refer to ***xorg.conf** (5x)* for general configuration details and for options that can be used with all input drivers. This section only covers configuration details specific to this driver.

> **Option *"Device" "path"***
> : sets the path to the raw HID device to which the tablet was assigned. This option is mandatory.
> 
> **Option *"MinX" "int"***
> **Option *"MaxX" "int"***
> **Option *"MinY" "int"***
> **Option *"MaxY" "int"***
> : sets the minimum and maximum values returned for the absolute X,Y axis of the pen tablet. These values default to 0-8000 for X and 0-6000 for Y. It should generally be safe to leave these values untouched.
> 
> **Option *"PressMin "int"***
> **Option *"PressMax "int"***
> : sets the minimum and maximum values returned for the pressure sensitive tip. These values default to 0-127. It should generally be safe to leave these values untouched.
> 
> **Option *"PressDiv" "int"***
> : sets the divider for the returned pressure value. This option will allow you to return a smaller set of values for the pressure sensitive tip allowing for finer control. The returned value is computed as follows:
> 
> *X / PressDiv = returned value*
> : where X equals the value read from the tablet.

## See Also

***Xorg** (1x)* , ***xorg.conf** (5x)* , ***xorgconfig** (1x)* , ***Xserver** (1x)* , ***[x](https://linux.die.net/man/7/x)** (7)* .

## Authors

Brian Goines <[bgoines78@comcast.net](mailto:bgoines78@comcast.net)>