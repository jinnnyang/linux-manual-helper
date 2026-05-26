---
title: "ati(4): ATI video driver - Linux man page"
source: "https://linux.die.net/man/4/ati"
---

# ati(4) - Linux man page

## Name

ati - ATI video driver

## Synopsis

```
Section Device  Identifier devname  Driver ati  ...
EndSection
```

## Description

**ati** is an Xorg wrapper driver for ATI video cards. It autodetects whether your hardware has a Radeon, Rage 128, or Mach64 or earlier class of chipset, and loads the ***[radeon](https://linux.die.net/man/4/radeon)** (4)* , ***[r128](https://linux.die.net/man/4/r128)** (4)* , or mach64 driver as appropriate.

## Supported Hardware

The **ati** driver supports Radeon, Rage 128, and Mach64 and earlier chipsets by loading those drivers. See those manpages for specific cards supported.

## Configuration Details

Please refer to ***[xorg.conf](https://linux.die.net/man/5/xorg.conf)** (5)* for general configuration details, and the specific card driver for driver configuration details.

## See Also

***[xorg](https://linux.die.net/man/1/xorg)** (1)* , ***[xorg.conf](https://linux.die.net/man/5/xorg.conf)** (5)* , ***[xserver](https://linux.die.net/man/1/xserver)** (1)* , ***[x](https://linux.die.net/man/7/x)** (7)* , ***[r128](https://linux.die.net/man/4/r128)** (4)* , ***[radeon](https://linux.die.net/man/4/radeon)** (4)*

## Authors

See the individual driver pages for authors.